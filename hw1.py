# ==================== HW1 - Q1 ====================
lengths    = [18, 24, 22, 20, 24, 18]
brightness = [2, 4, 6, 7, 8, 5]
labels     = ["S", "S", "S", "B", "B", "B"]

length_errors = 0
bright_errors = 0

print("Sample | True | Length-rule | Brightness-rule")
for i in range(6):
    # length rule
    if lengths[i] < 21:
        pred_len = "S"
    else:
        pred_len = "B"

    # brightness rule
    if brightness[i] < 6:
        pred_br = "S"
    else:
        pred_br = "B"

    # count errors
    if pred_len != labels[i]:
        length_errors += 1
    if pred_br != labels[i]:
        bright_errors += 1

    print(f"F{i+1}     | {labels[i]}    | {pred_len}           | {pred_br}")

print("Length rule errors    :", length_errors)
print("Brightness rule errors:", bright_errors)
if bright_errors < length_errors:
    print("Better feature: brightness")
else:
    print("Better feature: length")


# ==================== HW1 - Q2 ====================
import matplotlib.pyplot as plt

widths = [4, 6, 4, 6, 5, 7]

xs_S = [brightness[i] for i in range(6) if labels[i] == "S"]
ys_S = [widths[i]     for i in range(6) if labels[i] == "S"]
xs_B = [brightness[i] for i in range(6) if labels[i] == "B"]
ys_B = [widths[i]     for i in range(6) if labels[i] == "B"]

plt.figure(figsize=(6, 5))
plt.scatter(xs_S, ys_S, marker="o", s=100, label="Salmon (S)")
plt.scatter(xs_B, ys_B, marker="^", s=100, label="Sea bass (B)")

for i in range(6):
    plt.annotate(f"F{i+1}", (brightness[i], widths[i]),
                 textcoords="offset points", xytext=(6, 6))

plt.xlabel("Brightness (0-10)")
plt.ylabel("Width (cm)")
plt.title("Fish in 2D feature space")
plt.grid(True)
plt.legend()
plt.savefig("hw1_scatter.png", dpi=200)
plt.show()