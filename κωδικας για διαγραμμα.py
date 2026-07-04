import matplotlib.pyplot as plt

B=[0.2222,0.2778,0.2632,0.1765,0.2778,0.2222,0.1765,0.2778]

B_mean = sum(B)/len(B)
B_min = min(B)
B_max = max(B)

print("Μέση τιμή:", round(B_mean*100,2),"%")
print("Ελάχιστη τιμή:", round(B_min*100,2),"%")
print("Μέγιστη τιμή:", round(B_max*100,2),"%")

a = 2.2
lower_error= B_mean -B_min
upper_error= B_max - B_mean

plt.errorbar(a,B_mean,yerr=[[lower_error],[upper_error]],fmt='o',capsize=8,markersize=8)

plt.xlabel("Φορτίο Κίνησης (erl)")
plt.ylabel("Πιθανότητα Απώλειας των κλήσεων  (B)")
plt.title("Παρουσίαση Μετρήσεων Προσομοίωσης για 8 μετρήσεις ")

plt.text(a+0.05,B_mean,f"{B_mean*100:.2f}%")
plt.text(a+0.05,B_max,f"{B_max*100:.2f}%")

plt.text(a+0.05,B_min,f"{B_min*100:.2f}%")

plt.grid()

plt.ylim(0,0.4)
plt.xlim(1.25,3.25)

plt.show()