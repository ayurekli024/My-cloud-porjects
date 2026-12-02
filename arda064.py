import turtle
import random

def read_config():
    try:
        depth = int(input())
        branch_len = int(input())
        seed_val = int(input())

        # Derinlik 1-6 arasında olmalı, gövde uzunluğu pozitif olmalı
        if not (1 <= depth <= 6) or branch_len <= 0:
            raise ValueError

        return depth, branch_len, seed_val

    except ValueError:
        print("Hata: Parametreler aralik disinda!")
        return None


def draw_tree(t, depth, branch_len):
    # Taban Durum (Base Case): En uç dallar yaprak kabul edilir
    if depth == 0 or branch_len < 5:
        return (0, 1)  # (dal_sayisi=0, yaprak_sayisi=1)

    # Gövdeyi çiz
    t.forward(branch_len)

    # Rastgele dallanma açıları ve küçülme oranı
    angle_right = random.randint(15, 35)
    angle_left = random.randint(15, 35)
    reduction = random.uniform(0.65, 0.80)

    # 1. Sağa Dallanma
    t.right(angle_right)
    right_branches, right_leaves = draw_tree(t, depth - 1, branch_len * reduction)

    # 2. Sola Dallanma (Toplam açı kadar sola dönülür)
    t.left(angle_right + angle_left)
    left_branches, left_leaves = draw_tree(t, depth - 1, branch_len * reduction)

    # 3. Geri İzleme (Backtracking): Başlangıç konumuna ve açısına dön
    t.right(angle_left)
    t.backward(branch_len)

    # Toplam dal (mevcut dal = 1) ve yaprak hesaplama
    total_branches = 1 + right_branches + left_branches
    total_leaves = right_leaves + left_leaves

    return (total_branches, total_leaves)


def main():
    config = read_config()
    if config is None:
        return

    depth, branch_len, seed_val = config

    # Rastgele sayı üretecini sabit kılan tohum
    random.seed(seed_val)

    t = turtle.Turtle()
    t.left(90)  # Çizimi yukarı yönlendirme
    t.speed(0)

    branches, leaves = draw_tree(t, depth, branch_len)

    print(f"Toplam Dal Sayisi: {branches}")
    print(f"Toplam Yaprak Sayisi: {leaves}")


if __name__ == "__main__":
    main()  
    turtle.done()