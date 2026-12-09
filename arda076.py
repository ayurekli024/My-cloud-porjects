class AcademicError(Exception):
    """Akademik kural ihlallerinde fırlatılan özel hata sınıfı."""
    pass


class Person:
    total_people = 0  # Sınıf değişkeni: Oluşturulan toplam kişi sayacı

    def __init__(self, name, national_id):
        Person.total_people += 1
        self.system_id = Person.total_people
        self.name = name
        self.__national_id = national_id  # Private nitelik

    def get_national_id(self):
        return self.__national_id

    def get_role(self):
        return "Genel Kişi"

    def __str__(self):
        return f"[{self.system_id}] {self.name}"


class Student(Person):
    passing_gpa = 2.00  # Sınıf değişkeni: Geçme sınırı

    def __init__(self, name, national_id, student_no, gpa=0.0):
        super().__init__(name, national_id)
        self.student_no = student_no
        self.__gpa = 0.0
        self.set_gpa(gpa)  # Doğrulama kontrolünden geçirerek atar

    # Getter ve Setter (Kapsülleme)
    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, new_gpa):
        if not (0.0 <= new_gpa <= 4.0):
            raise AcademicError(f"Geçersiz GPA değeri ({new_gpa}): 0.0 ile 4.0 arasında olmalıdır.")
        self.__gpa = round(new_gpa, 2)

    def is_honor_student(self):
        return self.__gpa >= 3.50

    # Metot Ezme (Overriding)
    def get_role(self):
        return "Lisans Öğrencisi"

    def __str__(self):
        return f"{super().__str__()} | No: {self.student_no} | GPA: {self.__gpa}"

    def __repr__(self):
        return f"Student('{self.name}', '{self.student_no}', {self.__gpa})"

    # Karşılaştırma Operatörleri (Dunder Metotlar)
    def __eq__(self, other):
        if not isinstance(other, Student):
            return False
        return self.student_no == other.student_no

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.__gpa < other.__gpa

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.__gpa > other.__gpa


class Course:
    def __init__(self, code, title, capacity):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.students = []  # Kompozisyon: Student nesneleri listesi

    def enroll(self, student):
        if not isinstance(student, Student):
            raise TypeError("Derse yalnızca Student nesnesi kaydedilebilir.")
        if len(self.students) >= self.capacity:
            raise AcademicError(f"{self.code} dersi dolu! (Kapasite: {self.capacity})")
        if student in self.students:  # Arka planda Student.__eq__ çalışır
            raise AcademicError(f"{student.name} zaten {self.code} dersine kayıtlı.")
        self.students.append(student)

    def average_gpa(self):
        if len(self.students) == 0:
            return 0.0
        total = 0.0
        for s in self.students:
            total += s.get_gpa()
        return round(total / len(self.students), 2)

    # Koleksiyon Metotları
    def __len__(self):
        return len(self.students)

    def __getitem__(self, index):
        return self.students[index]

    # Operatör Aşırı Yükleme (+ ve -)
    def __add__(self, other):
        if not isinstance(other, Course):
            return NotImplemented
        merged_code = f"{self.code}+{other.code}"
        merged_title = f"{self.title} & {other.title}"
        merged_capacity = self.capacity + other.capacity
        new_course = Course(merged_code, merged_title, merged_capacity)

        for s in self.students:
            new_course.enroll(s)
        for s in other.students:
            if s not in new_course.students:
                new_course.enroll(s)
        return new_course

    def __sub__(self, student):
        if not isinstance(student, Student):
            return NotImplemented
        if student not in self.students:
            raise AcademicError(f"{student.name} bu derste kayıtlı değil, çıkarılamaz.")
        new_course = Course(self.code, self.title, self.capacity)
        for s in self.students:
            if s != student:
                new_course.enroll(s)
        return new_course

    def __str__(self):
        return f"Ders: {self.code} - {self.title} ({len(self)}/{self.capacity} Öğrenci)"


# ==========================================
# TEST VE ÇALIŞMA SENARYOSU
# ==========================================
if __name__ == "__main__":
    # 1. Öğrenci Nesneleri Oluşturma
    s1 = Student("Ahmet Yılmaz", "11111111111", "2026001", 3.45)
    s2 = Student("Zeynep Kaya", "22222222222", "2026002", 3.85)
    s3 = Student("Mehmet Demir", "33333333333", "2026003", 2.60)
    s4 = Student("Elif Şahin", "44444444444", "2026004", 3.10)

    print("Toplam Oluşturulan Kişi:", Person.total_people)  # 4
    print(s1)  # Student.__str__ çalışır
    # 2. Kapsülleme ve Hata Yakalama Testi
    try:
        s1.set_gpa(4.5)  # Geçersiz GPA -> AcademicError fırlatır
    except AcademicError as err:
        print("Yakalanan Hata:", err)

    # 3. Karşılaştırma ve Sıralama Testi (__gt__, __lt__, __repr__)
    print("Zeynep > Ahmet mi?:", s2 > s1)  # True (3.85 > 3.45)
    sirali_ogrenciler = sorted([s1, s2, s3, s4])  # __lt__ ile küçükten büyüğe sıralar
    print("GPA Sıralaması (repr):", sirali_ogrenciler)

    # 4. Ders Oluşturma ve Kompozisyon Testi
    cs101 = Course("CS101", "Programlamaya Giriş", 3)
    cs101.enroll(s1)
    cs101.enroll(s2)
    cs101.enroll(s3)

    print("\n" + str(cs101))
    print("CS101 Öğrenci Sayısı (len):", len(cs101))  # __len__ -> 3
    print("CS101 İlk Öğrenci ([0]):", cs101[0].name)  # __getitem__ -> Ahmet Yılmaz
    print("CS101 Ortalama GPA:", cs101.average_gpa())

    # 5. Kapasite Aşımı Testi
    try:
        cs101.enroll(s4)  # Kapasite 3 olduğu için hata verir
    except AcademicError as err:
        print("Kapasite Hatası:", err)

    # 6. Ders Birleştirme (+) ve Öğrenci Çıkarma (-) Operatörleri
    cs102 = Course("CS102", "Veri Yapıları", 2)
    cs102.enroll(s2)  # Zeynep iki derste de var (tekrar eklenmeyecek)
    cs102.enroll(s4)

    birlesik_ders = cs101 + cs102  # Course.__add__ çalışır
    print("\nBirleşik Ders:", birlesik_ders)

    guncel_ders = birlesik_ders - s3  # Course.__sub__ çalışır (Mehmet çıkarıldı)
    print("Mehmet Çıkarıldıktan Sonra:", guncel_ders)