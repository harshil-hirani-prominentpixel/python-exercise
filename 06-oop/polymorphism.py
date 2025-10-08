class English:
    def greet(self):
        print("Hello!")

class Spanish:
    def greet(self):
        print("¡Hola!")

class French:
    def greet(self):
        print("Dola!")

def say_hello(language):
    language.greet()  

e = English()
s = Spanish()
f = French()

say_hello(e)  
say_hello(s)
say_hello(f) 
