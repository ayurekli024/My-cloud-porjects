import tkinter as tk


def calculate_payment():

        principal = float(entry_principal.get())
        annual_rate = float(entry_rate.get())
        years = int(entry_years.get())

        # Aylık faiz oranı ve toplam ay sayısı
        monthly_rate = (annual_rate / 100) / 12
        months = years * 12

        if monthly_rate == 0:
            monthly_payment = principal / months
        else:
            # Standart aylık taksit (annüite) formülü
            monthly_payment = (
                principal
                * (monthly_rate * (1 + monthly_rate) ** months)
                / ((1 + monthly_rate) ** months - 1)
            )

        # Sonucu görseldeki formatta ($1,592.18) yazdır
        label_result.config(text=f"${monthly_payment:,.2f}")



# Ana pencere ayarları
root = tk.Tk()
root.title("Mortgage")
root.resizable(False, False)

# Satır 0: Principal
tk.Label(root, text="Principal:", anchor="e", width=22, padx=5, pady=5).grid(
    row=0, column=0, sticky="e"
)
entry_principal = tk.Entry(root, width=12)
entry_principal.insert(0, "300000")
entry_principal.grid(row=0, column=1, sticky="w", padx=5, pady=5)

# Satır 1: Interest rate (as percent)
tk.Label(
    root,
    text="Interest rate (as percent):",
    anchor="e",
    width=22,
    padx=5,
    pady=5,
).grid(row=1, column=0, sticky="e")
entry_rate = tk.Entry(root, width=6)
entry_rate.insert(0, "4.9")
entry_rate.grid(row=1, column=1, sticky="w", padx=5, pady=5)

# Satır 2: Number of years
tk.Label(
    root, text="Number of years:", anchor="e", width=22, padx=5, pady=5
).grid(row=2, column=0, sticky="w")
entry_years = tk.Entry(root, width=4)
entry_years.insert(0, "30")
entry_years.grid(row=2, column=1, sticky="w", padx=5, pady=5)

# Satır 3: Hesaplama Butonu (iki sütunu kaplar)
btn_calculate = tk.Button(
    root, text="Calculate Monthly Payment", command=calculate_payment
)
btn_calculate.grid(row=3, column=0, columnspan=2, pady=6, ipadx=10)

# Satır 4: Monthly payment sonucu
tk.Label(
    root, text="Monthly payment:", anchor="e", width=22, padx=5, pady=5
).grid(row=4, column=0, sticky="e")
label_result = tk.Label(
    root, text="$1,592.18", relief="sunken", anchor="w", width=10, padx=3
)
label_result.grid(row=4, column=1, sticky="w", padx=5, pady=5)

root.mainloop()