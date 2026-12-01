
class Item:
    def __init__(self, id, judul):
        self.__id = id
        self.__judul = judul

    def mendapatkan_id(self):
        return self.__id

    def mendapatkan_judul(self):
        return self.__judul


class Tugas(Item):
    def __init__(self, id, judul, deskripsi, status="Belum selesai"):
        super().__init__(id, judul)
        self.__deskripsi = deskripsi
        self.__status = status

    def mendapatkan_data(self):
        return {
            "id": self.mendapatkan_id(),
            "judul": self.mendapatkan_judul(),
            "deskripsi": self.__deskripsi,
            "status": self.__status
        }

    def menampilkan_tugas(self):
        print("ID       :", self.mendapatkan_id())
        print("Judul    :", self.mendapatkan_judul())
        print("Deskripsi:", self.__deskripsi)
        print("Status   :", self.__status)
