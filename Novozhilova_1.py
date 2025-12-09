Num_char=25
Num_pages=100
Num_lines=50
Mem_char=4
Mem_disk=1509949.44
Char_of_book=Num_char * Num_lines * Num_pages
Mem_of_book=Char_of_book * Mem_char
Book_of_disk= int(Mem_disk // Mem_of_book)
print(f"Количество книг, помещающихся на дискету: {Book_of_disk}")

