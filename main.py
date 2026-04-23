import numpy as np

# Завдання 1

array = np.array([12, -5, 7, 9, -3, 15])

new_array = np.append(array,10)
print(new_array)

# Завдання 2

array = np.array([[5, 2, 8],[1, 7, 4],[3, 6, 9]])
new_array = np.delete(array, 1, axis=1)
print(new_array)

# Завдання 3

conversions = np.array([50, 65, 80, 45, 70, 90, 55, 85, 60, 75])
print(np.median(conversions))
print(np.var(conversions))
print(np.std(conversions))



uniform_array = np.random.uniform(0, 100, 10)     # рівномірний розподіл
int_array = np.random.randint(0, 100, 10)         # цілі числа
real_array = np.random.random(10)                 # дійсні числа (0-1)
normal_array = np.random.normal(50, 15, 10)       # нормальний розподіл

new_conversions = np.concatenate([conversions,uniform_array,int_array,normal_array,real_array])

print(np.sort(conversions))
print(real_array)
print(uniform_array)
print(normal_array)
print(int_array)

mean_new_conversions = np.mean(new_conversions)

print(mean_new_conversions)

if mean_new_conversions > 2000:
    print('Mean of new_conversions is over 2000')
else:
    print('Mean of new_conversions isn\'t over 2000')