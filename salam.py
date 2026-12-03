
print("salam.py dimuat, __name__ =", __name__)

PESAN = "Halo"

def sapa(nama):
    return PESAN + ", " + nama + "!"

if __name__ == "__main__":
    print(sapa("penguji"))
