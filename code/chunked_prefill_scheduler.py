def schedule_next_step(waiting_queue, running_seqs, free_kv_blocks, token_budget=2048):
    batch = []
    tokens_used = 0

    # 1. Prioritize active decode sequences (1 token each) to protect ITL SLO
    for seq in list(running_seqs):
        if seq.needs_new_kv_block() and free_kv_blocks.count() == 0:
            # Preempt most-recently-admitted sequence (LIFO) to prevent thrashing
            victim = running_seqs.pop()
            free_kv_blocks.release(victim.kv_blocks)
            victim.reset_for_recompute()
            waiting_queue.appendleft(victim)
            continue
        if tokens_used + 1 <= token_budget:
            if seq.needs_new_kv_block():
                seq.append_block(free_kv_blocks.allocate())
            batch.append((seq, 1))  # 1 decode token
            tokens_used += 1

    # 2. Fill remaining compute budget with prefill chunks from waiting queue
    while waiting_queue and tokens_used < token_budget:
        seq = waiting_queue[0]
        remaining_prompt = seq.prompt_len - seq.num_computed_tokens
        chunk_size = min(remaining_prompt, token_budget - tokens_used)
        blocks_needed = seq.blocks_needed_for(chunk_size)
        if blocks_needed > free_kv_blocks.count():
            break  # Wait until KV memory frees up
        seq.allocate_blocks(free_kv_blocks.allocate_n(blocks_needed))
        batch.append((seq, chunk_size))
        tokens_used += chunk_size
        seq.num_computed_tokens += chunk_size
        if seq.num_computed_tokens == seq.prompt_len:
            waiting_queue.popleft()
            running_seqs.append(seq)
    return batch
