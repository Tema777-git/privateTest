#В ПРОГРЕССЕ. ЧТОТО С ХОДУ НЕ ПОНЯЛ КАК ЛУЧШЕ СДЕЛАТЬ
# функция округления 2.1 к 3 и тому подобное

from math import ceil

def might_calculator():
    heads = input("Введите количество голов")

    min_dragons_max_heads = ceil(int(heads) / 7)
    last_dragon_head = int(heads) % 7
    max_dragons_min_heads = ceil(int(heads) / 2)

    proshliy_might = 0
    tekushiy_dragons = min_dragons_max_heads
    while True:
        if tekushiy_dragons > max_dragons_min_heads:
            break
        ostavshiesiya_heads = heads
        dragons = []
        for nomer_dragon in range(tekushiy_dragons):

            dragons.append()

        dragons =
        tekushiy_might = max(tekushiy_might, proshliy_might)


if __name__ == '__main__':
    might_calculator()
