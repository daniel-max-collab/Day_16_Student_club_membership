students = (
    ("Daniel", 20),
    ("Arthur", 21),
    ("Venasi", 19),
    ("Dian", 22),
    ("Jess", 20),
)

# create two clubs as sets of student names (choose some overlap)
club_alpha = {"Arthur", "Dian", "Daniel"}
club_beta  = {"Daniel", "Jess", "vesasi"}

def list_members(club, club_name):
    print(f"Members of {club_name}:")
    for name in sorted(club):
        # find age from students tuple for nice output
        age = next((age for (n, age) in students if n == name), "N/A")
        print(f"- {name} (age {age})")
    print()

# list members
list_members(club_alpha, "Club Alpha")
list_members(club_beta, "Club Beta")

# common members
common = club_alpha & club_beta
print("Common members:", ", ".join(sorted(common)) if common else "None")
print()

# members unique to each club
unique_to_alpha = club_alpha - club_beta
unique_to_beta  = club_beta - club_alpha

print("Members unique to Club Alpha:", ", ".join(sorted(unique_to_alpha)) or "None")
print("Members unique to Club Beta:", ", ".join(sorted(unique_to_beta)) or "None")
