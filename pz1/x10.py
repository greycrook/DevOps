def raid_audit(alpha: set, beta: set, required: set) -> tuple[frozenset, frozenset, frozenset]:
    both = alpha & beta
    one = alpha ^ beta
    missing = required - (alpha | beta)
    return frozenset(both), frozenset(one), frozenset(missing)
