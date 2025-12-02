name = input("What is your name: ")
print("Welcome", name)

ai = input("Are you ready for a quick test? (yes or no): ")

if ai.lower() == "no":
    print("No problem, we are done here.")
    exit()

print("a ball is thrown straight upward with an initial velocity of 20m/s.")
print("Find the maximum height it reaches. (take g = 10m/s²)")
print("What formula will you use?")

print("""
a) v = u - gt
b) s = ut + 1/2gt²
c) v² = u² - 2gh
d) h = ut
e) t = u/g
""")

ans = input("Enter your answer (a-e): ")

a = "v = u - gt"
b = "s = ut + 1/2gt²"
c = "v² = u² - 2gh"
d = "h = ut"
e = "t = u/g"

if ans == "a":
    print("Option A:", a)
elif ans == "b":
    print("Option B:", b)
elif ans == "c":
    print("Option C:", c)
elif ans == "d":
    print("Option D:", d)
elif ans == "e":
    print("Option E:", e)
else:
    print("Invalid option")
