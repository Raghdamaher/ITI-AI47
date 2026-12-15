def Adagrad_LR_1var(X, y, alpha, epsilon, max_iterations, cost_tol=0.001):

    X = np.asarray(X, dtype=float).flatten()
    y = np.asarray(y, dtype=float).flatten()

    m = len(X)

    theta = np.zeros(2)
    v = np.zeros(2)

    X_b = np.c_[np.ones(m), X]

    all_theta_0 = []
    all_theta_1 = []
    all_losses = []
    all_predictions = []

    previous_cost = None

    for epoch in range(1, max_iterations + 1):

        h = X_b @ theta

        error = h - y

        j = np.sum(error ** 2) / (2 * m)

        if previous_cost is not None and abs(previous_cost - j) < cost_tol:
            break

        previous_cost = j

        gradient = (X_b.T @ error) / m

        v += gradient ** 2

        theta -= alpha * gradient / (np.sqrt(v) + epsilon)

        all_theta_0.append(theta[0])
        all_theta_1.append(theta[1])
        all_losses.append(j)
        all_predictions.append(h.copy())

    predictions = X_b @ theta

    error = predictions - y
    cost = np.sum(error ** 2) / (2 * m)

    print("****************** Training Report ********************\n")

    print(f"Adagrad converged after {epoch} epochs\n")

    print(f"theta_0_Opt : {theta[0]}")
    print(f"theta_1_Opt : {theta[1]}\n")

    print("Error Vector:")
    print(error)

    print(f"\nCost = {cost}\n")

    print("h(x) = y_predict:")
    print(predictions)

    print("\ny_actual:")
    print(y)

    return (all_theta_0, all_theta_1, all_losses,
            all_predictions, theta[0], theta[1])
=============================================================
def RMSProp_LR_1var(X, y, alpha, beta, epsilon, max_iterations, cost_tol=0.001):

    X = np.asarray(X, dtype=float).flatten()
    y = np.asarray(y, dtype=float).flatten()

    m = len(X)

    theta = np.zeros(2)
    v = np.zeros(2)

    X_b = np.c_[np.ones(m), X]

    all_theta_0 = []
    all_theta_1 = []
    all_losses = []
    all_predictions = []

    previous_cost = None

    for epoch in range(1, max_iterations + 1):

        h = X_b @ theta

        error = h - y

        j = np.sum(error ** 2) / (2 * m)

        if previous_cost is not None and abs(previous_cost - j) < cost_tol:
            break

        previous_cost = j

        gradient = (X_b.T @ error) / m

        # RMSProp update
        v = beta * v + (1 - beta) * (gradient ** 2)

        theta -= alpha * gradient / (np.sqrt(v) + epsilon)

        all_theta_0.append(theta[0])
        all_theta_1.append(theta[1])
        all_losses.append(j)
        all_predictions.append(h.copy())

    predictions = X_b @ theta

    error = predictions - y
    cost = np.sum(error ** 2) / (2 * m)

    print("*************** Training Report ***************\n")

    print(f"RMSProp converged after {epoch} epochs\n")

    print(f"theta_0_Opt : {theta[0]}")
    print(f"theta_1_Opt : {theta[1]}\n")

    print("Error Vector:")
    print(error)

    print(f"\nCost = {cost}\n")

    print("h(x) = y_predict:")
    print(predictions)

    print("\ny_actual:")
    print(y)

    return (all_theta_0, all_theta_1, all_losses,
            all_predictions, theta[0], theta[1])
=============================================================

def Adam_LR_1var(X, y, alpha, beta1, beta2, epsilon, max_iterations, cost_tol=0.001):

    X = np.asarray(X, dtype=float).flatten()
    y = np.asarray(y, dtype=float).flatten()

    m = len(X)

    theta = np.zeros(2)

    # Adam parameters
    mt = np.zeros(2)
    vt = np.zeros(2)

    X_b = np.c_[np.ones(m), X]

    all_theta_0 = []
    all_theta_1 = []
    all_losses = []
    all_predictions = []

    previous_cost = None

    for epoch in range(1, int(max_iterations) + 1):

        h = X_b @ theta

        error = h - y

        j = np.sum(error ** 2) / (2 * m)

        if previous_cost is not None and abs(previous_cost - j) < cost_tol:
            break

        previous_cost = j

        gradient = (X_b.T @ error) / m

        # Adam update
        mt = beta1 * mt + (1 - beta1) * gradient

        vt = beta2 * vt + (1 - beta2) * (gradient ** 2)

        # Bias correction
        mt_hat = mt / (1 - beta1 ** epoch)

        vt_hat = vt / (1 - beta2 ** epoch)

        theta -= alpha * mt_hat / (np.sqrt(vt_hat) + epsilon)

        all_theta_0.append(theta[0])
        all_theta_1.append(theta[1])
        all_losses.append(j)
        all_predictions.append(h.copy())

    predictions = X_b @ theta

    error = predictions - y
    cost = np.sum(error ** 2) / (2 * m)

    print("*************** Training Report ***************\n")

    print(f"Adam converged after {epoch} epochs\n")

    print(f"theta_0_Opt : {theta[0]}")
    print(f"theta_1_Opt : {theta[1]}\n")

    print("Error Vector:")
    print(error)

    print(f"\nCost = {cost}\n")

    print("h(x) = y_predict:")
    print(predictions)

    print("\ny_actual:")
    print(y)

    return (all_theta_0, all_theta_1, all_losses,
            all_predictions, theta[0], theta[1])
