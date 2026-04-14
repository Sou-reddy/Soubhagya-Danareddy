class A:
    def display(self,**kwargs):
        print(kwargs)

a=A()
a.display(sId=101,sName="Sou",sContact=123456789)