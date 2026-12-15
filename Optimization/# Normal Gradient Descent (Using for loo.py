# Normal Gradient Descent (Using for loops)

theta_0 = 0
theta_1 = 0

learning_rate = 0.01
tolerance = 1e-6
max_iterations = 1000
m = len(y)

for iteration in range(max_iterations):

    print(f"\n****************** Iteration {iteration} ********************")

    predictions = np.zeros(m)

    for i in range(m):
        predictions[i] = theta_0 + theta_1 * X[i]

    print("\nh(x):", predictions)
    errors = np.zeros(m)

    for i in range(m):
        errors[i] = predictions[i] - y[i]

    print("\nError Vector:")
    print(errors)
    cost = 0

    for i in range(m):
        cost += errors[i] ** 2

    cost /= (2 * m)

    print("\nj =", cost)
    d_theta_0 = 0
    d_theta_1 = 0

    for i in range(m):
        d_theta_0 += errors[i]
        d_theta_1 += errors[i] * X[i]

    d_theta_0 /= m
    d_theta_1 /= m

    print("\nGradient Vector:")
    print(np.array([[d_theta_0], [d_theta_1]]))
    gradient_norm = np.sqrt(d_theta_0**2 + d_theta_1**2)

    print("\nGradient Vector Norm:")
    print(gradient_norm)
    if gradient_norm < tolerance:
        break
    new_theta_0 = theta_0 - learning_rate * d_theta_0
    new_theta_1 = theta_1 - learning_rate * d_theta_1

    print("\ntheta_0_new :", new_theta_0)
    print("theta_1_new :", new_theta_1)

    theta_0, theta_1 = new_theta_0, new_theta_1

# Training Report
print("\n****************** Training Report ********************")

print(f"\nGradient Descent converged after {iteration} iterations")

print("\ntheta_0_Opt :", theta_0)
print("theta_1_Opt :", theta_1)

print("\nError Vector:")
print(errors)

print("\nj =", cost)

print("\nh(x) = y_predict:")
print(predictions)

print("\ny_actual:")
print(y)
##################################################################################
# Vectorized Gradient Descent

X_b = np.column_stack((np.ones(m), X))

theta = np.zeros(2)

learning_rate = 0.01
tolerance = 0.0001
max_iterations = 10000

for iteration in range(max_iterations):

    print(f"\n****************** Iteration {iteration} ********************")
    h = X_b @ theta

    print("\nh(x):", h)
    error = h - y

    print("\nError Vector:")
    print(error)
    cost = np.sum(error ** 2) / (2 * m)

    print("\nj =", cost)
    gradient = (X_b.T @ error) / m

    print("\nGradient Vector:")
    print(gradient.reshape(2, 1))
    gradient_norm = np.linalg.norm(gradient)

    print("\nGradient Vector Norm:")
    print(gradient_norm)
    if gradient_norm < tolerance:
        break
    new_theta = theta - learning_rate * gradient

    print("\ntheta_0_new :", new_theta[0])
    print("theta_1_new :", new_theta[1])

    theta = new_theta

print("\n****************** Training Report ********************")

print(f"\nGradient Descent converged after {iteration} iterations")

print("\ntheta_0_Opt :", theta[0])
print("theta_1_Opt :", theta[1])

print("\nError Vector:")
print(error)

print("\nj =", cost)

print("\nh(x) = y_predict:")
print(h)

print("\ny_actual:")
print(y)
##################################################################################
# Vectorized Multiple Linear Regression

m = X2.shape[0]
X2_b = np.column_stack((np.ones(m), X2))
theta = np.zeros((4, 1))

learning_rate = 0.0001
tolerance = 0.2
max_iterations = 10000

loss_history = []

for iteration in range(max_iterations):

    print("\n******************** Iteration", iteration, "********************")

    h = X2_b @ theta

    print("\nh(x):")
    print(h)
    error = h - y2

    print("\nError Vector:")
    print(error)

    j = np.dot(error.flatten(), error.flatten()) / (2 * m)

    print("\nCost =", j)

    loss_history.append(j)
    gradient = (X2_b.T @ error) / m

    print("\nGradient Vector:")
    print(gradient)

    gradient_norm = np.linalg.norm(gradient)

    print("\nGradient Vector Norm:")
    print(gradient_norm)
    theta_new = theta - learning_rate * gradient

    print("\nUpdated Theta:")
    print(theta_new)

    theta = theta_new

    if gradient_norm < tolerance:
        break




print("\n******************** Training Report ********************")

print("\nGradient Descent stopped after", iteration + 1, "iterations")

print("\nOptimal Theta:")
print(theta)
h = X2_b @ theta

error = h - y2

j = np.sum(error ** 2) / (2 * m)

print("\nFinal Error Vector:")
print(error)

print("\nFinal Cost =", j)

print("\nPredicted Values:")
print(h)

print("\nActual Values:")
print(y2)

