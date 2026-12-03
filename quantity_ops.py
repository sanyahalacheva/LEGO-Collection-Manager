"""Pure, testable counting rules for incremental LEGO inventory input."""


def add_found(owned: int, required: int, addition: int) -> int:
    """Return the new owned count; reject invalid additions instead of truncating."""
    owned, required, addition = int(owned), int(required), int(addition)
    if required < 0 or owned < 0 or owned > required:
        raise ValueError('Невалидни текущи количества')
    if addition < 0:
        raise ValueError('Добавеното количество не може да е отрицателно')
    if addition > required - owned:
        raise ValueError(f'Липсват само {required-owned} бр., а са въведени {addition}')
    return owned + addition
