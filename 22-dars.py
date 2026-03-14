# gap = " 123hello123world123 "
# print(gap[4:9].capitalize() + " " + gap[12:17].capitalize())

# gap = "Python2025on"
# gap = gap[0:6] + "****" + gap[-2:]
# print(gap)

# gap = "  Python ProGrammING  "
# gap = gap.strip("  ").capitalize()
# gap = gap + str(len(gap))
# print(gap)

# ism = "Usmonjon"
# familiya = "Aliyev"
# soz = ism[0:3] + familiya[-3:] + str(len(ism) + len(familiya)) + "@gmail.com"
# print(soz)

gap = "---World0221Hello---"
gap = gap.strip("---")
gap = gap[9:14].upper() + str(len(gap[5:9]) * "-") + gap[0:5].upper()
print(gap)
gap = "---World0221Hello---"

gap = gap.strip("---")
soz = int(gap[5]) + int(gap[6]) + int(gap[7]) + int(gap[8])
gap = gap[9:14].upper() + soz * "-" + gap[0:5].upper()
print(gap)