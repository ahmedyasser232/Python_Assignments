def read_lines(path):
    with open(path , "r" , encoding="utf-8") as file :
        lines=file.readlines()
        cleand_lines = []
        for line in lines:   
             cleand_lines.append(line.rstrip("\n"))
        return cleand_lines

def write_lines(path, lines) :
    with open ( path , "w" , encoding="utf-8") as file :
        for line in lines :
            file.write(line + "\n")

def count_words(path):
    with open(path,"r", encoding="utf-8") as file :
        lines = file.readlines()
        numbers_of_words = 0
        for line in lines :
            numbers_of_words += len(line.split())
        return numbers_of_words