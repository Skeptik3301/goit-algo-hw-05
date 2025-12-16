import timeit

def build_shift_table(pattern):
    table = {}
    length = len(pattern)
    for i in range(length - 1):
        table[pattern[i]] = length - 1 - i
    return table

def boyer_moore_search(text, pattern):
    shift_table = build_shift_table(pattern)
    i = 0
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))
    return -1

def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    M = len(pattern)
    N = len(text)
    lps = compute_lps(pattern)
    i = j = 0
    while i < N:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == M:
            return i - j
        elif i < N and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

def rabin_karp_search(text, pattern):
    d = 256
    q = 101
    M = len(pattern)
    N = len(text)
    p = 0
    t = 0
    h = 1
    if M > N: return -1 
    for i in range(M - 1):
        h = (h * d) % q

    for i in range(M):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(N - M + 1):
        if p == t:
            if text[i:i + M] == pattern:
                return i
        if i < N - M:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + M])) % q
            if t < 0:
                t = t + q
    return -1

def read_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return "Це тестовий текст для перевірки алгоритмів, якщо файл не знайдено."

if __name__ == "__main__":

    text1 = read_file("article1.txt")
    text2 = read_file("article2.txt")

    real_sub_1 = "алгоритм" 
    real_sub_2 = "методи"   
    
    
    fake_sub = "вигаданий_підрядок_xyz"

    algorithms = [
        ("Boyer-Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin-Karp", rabin_karp_search)
    ]

    print(f"{'Algorithm':<15} | {'Text':<10} | {'Pattern Type':<10} | {'Time (sec)':<10}")
    print("-" * 55)

    for name, func in algorithms:
        
        time = timeit.timeit(lambda: func(text1, real_sub_1), number=100)
        print(f"{name:<15} | Text 1     | Existing   | {time:.5f}")
        
       
        time = timeit.timeit(lambda: func(text1, fake_sub), number=100)
        print(f"{name:<15} | Text 1     | Fake       | {time:.5f}")

       
        time = timeit.timeit(lambda: func(text2, real_sub_2), number=100)
        print(f"{name:<15} | Text 2     | Existing   | {time:.5f}")
        
       
        time = timeit.timeit(lambda: func(text2, fake_sub), number=100)
        print(f"{name:<15} | Text 2     | Fake       | {time:.5f}")
        print("-" * 55)