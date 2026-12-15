# MST Blitz revisi: Kruskal yang hemat langkah.
# Semua angka ditarik sekali jalan dari iterator hasil split,
# edge langsung berpasangan jadi tuple lewat zip tiga arah,
# jadi tidak ada daftar int raksasa yang mampir di memori.
# Urutan sort cukup kunci bobotnya saja.
# Union-find memakai path halving plus union by size,
# total dijumlah sebagai int Python persis apa adanya
# karena bobotnya bisa jauh melewati batas 64 bit.
# Graf yang tidak nyambung dijawab -1, satu vertex dijawab 0.
import os
from operator import itemgetter


def solve(data):
    # dua angka pembuka adalah jumlah vertex dan jumlah edge
    it = iter(map(int, data.split()))
    n = next(it)
    next(it)
    edges = list(zip(it, it, it))
    edges.sort(key=itemgetter(2))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for u, v, w in edges:
        # naik ke akar u, jalan yang dilewati dipotong separuh
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # yang pohonnya lebih kecil nempel ke yang lebih besar
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    # grader menaruh satu file .in, jawaban ditulis .out senama
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        answer = solve(fh.read())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
