def evaluate_position_consistency(forward_winners: list[str], swapped_winners: list[str]) -> dict:
    consistent = sum(1 for f, s in zip(forward_winners, swapped_winners) if (f == 'A' and s == 'B') or (f == 'B' and s == 'A') or (f == 'TIE' and s == 'TIE'))
    total = len(forward_winners)
    return {'total': total, 'consistent': consistent, 'consistency_rate': round(consistent / max(1, total), 4)}
