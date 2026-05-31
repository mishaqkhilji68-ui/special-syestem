class iostring():
    def __init__(self):
        self.str1=""
    def up(self):
        self.str1=input("enter string:")
    def plote(self):
        print("the string you want in uppercase is here: ",self.str1.upper())
vii=iostring()
vii.up()
vii.plote()