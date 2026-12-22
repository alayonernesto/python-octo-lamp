# This is a comment...

#Variables

#integer values:
una = 1

#string values:
dos = 'un string'
dosymedio = "otro string"
dosdostercios = """Este string puede ser
                    multilinea, usado como docstring"""

#decimal values
tres = 2.234

#boolean values:
cuatro = False
cinco = True


def saludar():

    if True:
        print("Answer")
        print("True")
    else:
        print("Answer")
        print("False")

#lists:
lista = ['uno', 'dos', 'tres', 'cuatro', 3, True, saludar]
lista.append('cinco')
lista.insert(1, 'ses')
elem = lista.pop()  # cinco

lista.__contains__('cinco')


if __name__ == '__main__':
    saludar()

