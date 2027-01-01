def parameter_pairs(fasts, slows, min_ratio=2):
    pairs = []
    for fast in fasts:
        for slow in slows:
            if slow >= min_ratio * fast:
                pairs.append((fast, slow))
    return pairs


print(parameter_pairs([10, 20, 50], [20, 50, 100]))
