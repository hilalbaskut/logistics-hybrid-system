def hash_type_b(key: str, table_size: int) -> int:
    """
    Tip B Hash Fonksiyonu: Polynomial Rolling Hash
    Her karakteri pozisyona göre ağırlıklandırır.
    hash = (c0 * p^0 + c1 * p^1 + c2 * p^2 + ...) % table_size
    p = 31 (asal sayı), mod = table_size
    """
    p = 31
    hash_value = 0
    p_power = 1

    for char in key:
        hash_value = (hash_value + ord(char) * p_power) % table_size
        p_power = (p_power * p) % table_size

    return hash_value