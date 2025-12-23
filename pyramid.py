import main

def pyr(a):
    b = a.split()
    s1 = float(b[0])
    s2 = float(b[1])
    h = float(b[2])
    return 1 / 3 * h * (s1 + s2 + (s1 * s2) ** (1 / 2))

if __name__ == "__main__":
    main()