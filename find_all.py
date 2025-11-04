def find_all(head_str: str, substr: str, overlapping: bool = True) -> list[int]:
    result = []
    ind = 0
    ind = head_str.find(substr, ind)
    while (ind != -1):
        result.append(ind)
        if not overlapping:
            ind += len(substr) - 1
        ind = head_str.find(substr, ind + 1)
    return result
