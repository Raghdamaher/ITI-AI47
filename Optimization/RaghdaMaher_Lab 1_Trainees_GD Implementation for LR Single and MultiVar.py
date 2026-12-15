#without vectorization
theta_0 = 0
theta_1 = 0

alpha = 0.01

iterations = 1000
m = len(X)
for i in range(iterations):

    print("\n****************** Iteration", i, "********************")

    # Step 2: Prediction
    h = np.zeros(m)

    for k in range(m):
        h[k] = theta_0 + theta_1 * X[k]

    print("\nh(x):", h)

    # Step 3: Error and Cost
    error = np.zeros(m)

    for k in range(m):
        error[k] = h[k] - y[k]

    print("\nError Vector:")
    print(error)

    j = 0

    for k in range(m):
        j += error[k] ** 2

    j = j / (2 * m)

    print("\nj =", j)

    # Step 4: Gradient
    grad_theta_0 = 0
    grad_theta_1 = 0

    for k in range(m):
        grad_theta_0 += error[k]
        grad_theta_1 += error[k] * X[k]

    grad_theta_0 = grad_theta_0 / m
    grad_theta_1 = grad_theta_1 / m

    gradient_vector = np.array([
        [grad_theta_0],
        [grad_theta_1]
    ])

    print("\nGradient Vector:")
    print(gradient_vector)

    gradient_norm = np.sqrt(
        grad_theta_0 ** 2 + grad_theta_1 ** 2
    )

    print("\nGradient Vector Norm:")
    print(gradient_norm)

    # Step 5: Update Parameters
    theta_0_new = theta_0 - alpha * grad_theta_0
    theta_1_new = theta_1 - alpha * grad_theta_1

    print("\ntheta_0_new:", theta_0_new)
    print("theta_1_new:", theta_1_new)

    theta_0 = theta_0_new
    theta_1 = theta_1_new

    # Check convergence
    if gradient_norm < 1e-6:
        break

##################################################################################
##################################################################################


# Vectorized Gradient Descent

X_b = np.column_stack((np.ones(m), X))

theta = np.zeros(2)

learning_rate = 0.01
tolerance = 0.001
max_iterations = 10000

for iteration in range(max_iterations):

    print("\n****************** Iteration", iteration, "********************")

    # Step 2: Prediction
    h = X_b @ theta

    print("\nh(x):", h)

    # Step 3: Error and Cost
    error = h - y

    print("\nError Vector:")
    print(error)

    j = np.dot(error, error) / (2 * m)

    print("\nj =", j)

    # Step 4: Gradient
    gradient = (X_b.T @ error) / m

    print("\nGradient Vector:")
    print(gradient.reshape(2, 1))

    gradient_norm = np.linalg.norm(gradient)

    print("\nGradient Vector Norm:")
    print(gradient_norm)

    # Step 5: Update Parameters
    theta_new = theta - learning_rate * gradient

    print("\ntheta_0_new:", theta_new[0])
    print("theta_1_new:", theta_new[1])

    theta = theta_new

    # Check convergence
    if gradient_norm < tolerance:
        break

print("\n****************** Training Report ********************")

print("\nGradient Descent converged after", iteration, "iterations")

print("\ntheta_0_Opt:", theta[0])
print("theta_1_Opt:", theta[1])

# Final prediction and cost
h = X_b @ theta
error = h - y

j = np.dot(error, error) / (2 * m)

print("\nError Vector:")
print(error)

print("\nCost =", j)

print("\nh(x) = y_predict:")
print(h)

print("\ny_actual:")
print(y)
y_mean = np.mean(y)

ss_total = np.sum((y - y_mean) ** 2)
ss_residual = np.sum((y - h) ** 2)

r2 = 1 - (ss_residual / ss_total)

print("\nR2 Score:", r2)
##################################################################################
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