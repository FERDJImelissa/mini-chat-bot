import difflib

class Chatbot:
    def __init__(self):
        self.memoire = {
            "bonjour": "Salut à toi ! 😊",
            "comment ça va": "Je vais super bien, merci ! Et toi ?",
            "qui es-tu": "Je suis un chatbot simple écrit en Python.",
            "aide": "Je peux te répondre si tu dis : bonjour, qui es-tu, comment ça va, etc."
        }

    def repondre(self, texte):
        texte = texte.lower()
        if texte in self.memoire:
            return self.memoire[texte]
        else:
            correspondances = difflib.get_close_matches(texte, self.memoire.keys(), n=1, cutoff=0.6)
            if correspondances:
                return f"Tu voulais dire '{correspondances[0]}' ? {self.memoire[correspondances[0]]}"
            else:
                reponse = input("Je ne connais pas cette phrase 😅. Quelle réponse dois-je apprendre ?\n👉 ")
                self.memoire[texte] = reponse
                return "Merci ! J’ai appris quelque chose de nouveau 🤓"

if __name__ == "__main__":
    bot = Chatbot()
    print("💬 Chatbot Python (tape 'quit' pour arrêter)")
    while True:
        user = input("Vous : ")
        if user.lower() == "quit":
            print("👋 À bientôt !")
            break
        print("Bot :", bot.repondre(user))
