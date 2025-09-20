# class statement called Profile 
class Profile:
# def statement comprises of the required attributes
    def __init__(self, name, favorite_language, hobby, tech_stack, github_username, fun_fact):
        self.name = name
        self.favorite_language = favorite_language
        self.hobby = hobby  
        self.tech_stack = tech_stack
        self.github_username = github_username
        self.fun_fact = fun_fact

# def statement for introduction
    def introduce(self):
        print(f"Hi, I am {self.name}. I love {self.favorite_language} and my hobby is {self.hobby}.")

# def statement for showing the tech stack
    def show_stack(self):
        print(f"{self.name}'s Tech Stack:")
        for tool in self.tech_stack:
            print(f"* {tool}")

# def statement for the github link
    def github_link(self):
        return f"https://github.com/{self.github_username}"


# Creating your profile with your details
profile = Profile(
    name="Nangoli Samuel",
    favorite_language="English",
    hobby="Playing Games",
    tech_stack=["Git & GitHub", "React", "Python", "Figma", "Firebase", "React Native", "HTML & CSS"],
    github_username="SamuelNangoli",
    fun_fact="I am a guy who will fix your WiFi, build an app, and still score goals in a game."
)

# Using the methods

profile.introduce()
profile.show_stack()
print("GitHub:", profile.github_link())
