#1
# f = open('hello.txt','w')
# f.write('Orozaly\n')
# f.close()
#
#
# #2
# file = open('hello.txt','r')
# print(file.read())
# file.close()
#
# #3
# f = open('about.txt','w')
# f.write('Orozaly\n,')
# f.write('Bekbolot\n,')
# f.write('Omyrbek\n,')
# f.close()
#
#
# #4
# file = open('about.txt','r')
# print(file.read())
# file.close()
#
#
# #5
# f = open('word.txt','w')
# f.write('BMW\n,')
# f.close()
#
#
# #6
# file = open('word.txt','r')
# text = file.read()
# print(len(text))
# file.close()
#
#
# #7
# f = open('note.txt','w')
# f.write('Python жакшы тил\n,')
# f.write('Мен аны уйронуп жатам\n,')
#
#
# #8
file = open('numbers.txt','w')
file.write('5')
file = open('numbers.txt','r')
print(file.read())
file.close()



#9
file = open('city.txt','w')
file.write('Manas')
file = open('city.txt','r')
text = (file.read())
print(text.upper())
file.close()


#10
file = open('test.txt','w')
file.write('')
print('Файл пустой')
file.close()


