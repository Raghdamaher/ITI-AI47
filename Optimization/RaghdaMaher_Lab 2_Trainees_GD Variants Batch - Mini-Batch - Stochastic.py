
def Batch_GD_LR_1var(X, y, alpha, max_iters, grad_tol=0.001, cost_tol=0.001):

    X = np.asarray(X, dtype=float).ravel()
    y = np.asarray(y, dtype=float).ravel()
    m = len(X)

    theta_0, theta_1 = 0.0, 0.0

    all_theta_0, all_theta_1 = [theta_0], [theta_1]
    losses, all_hypothesis = [], []
    previous_cost = None

    for epoch in range(max_iters):

        # Calculate hypothesis
        h = theta_0 + theta_1 * X

        # Calculate error
        error = h - y

        # Calculate cost
        cost = np.sum(error ** 2) / (2 * m)

        # Calculate gradients
        grad_0 = np.sum(error) / m
        grad_1 = np.sum(error * X) / m

        gradient = np.array([[grad_0], [grad_1]])
        grad_norm = np.linalg.norm(gradient)

        losses.append(cost)
        all_hypothesis.append(h.copy())

        # Print iteration details
        print("*" * 20, f"Iteration {epoch}", "*" * 20)

        print("h(x):", h)
        print("Error Vector:", error)
        print("j =", cost)
        print("Gradient Vector:", gradient)
        print("Gradient Vector Norm:", grad_norm)

        # Check gradient convergence
        if grad_norm < grad_tol:
            print("Gradient convergence reached!")
            break

        # Update parameters
        new_theta_0 = theta_0 - alpha * grad_0
        new_theta_1 = theta_1 - alpha * grad_1

        print("theta_0_new:", new_theta_0)
        print("theta_1_new:", new_theta_1)

        all_theta_0.append(new_theta_0)
        all_theta_1.append(new_theta_1)

        # Calculate new cost
        new_error = (new_theta_0 + new_theta_1 * X) - y
        new_cost = np.sum(new_error ** 2) / (2 * m)

        theta_0, theta_1 = new_theta_0, new_theta_1

        # Check cost convergence
        if previous_cost is not None and abs(previous_cost - new_cost) < cost_tol:
            print("Cost convergence reached!")
            break

        previous_cost = new_cost

    # Final hypothesis and cost
    final_h = theta_0 + theta_1 * X
    final_error = final_h - y
    final_cost = np.sum(final_error ** 2) / (2 * m)

    all_hypothesis.append(final_h.copy())

    if len(losses) == 0 or not np.isclose(losses[-1], final_cost):
        losses.append(final_cost)

    print("\n" + "=" * 60)
    print("FINAL RESULTS")
    print("Optimal theta_0:", theta_0)
    print("Optimal theta_1:", theta_1)
    print("Final loss:", final_cost)
    print("=" * 60)

    return (
        np.array(all_theta_0),
        np.array(all_theta_1),
        np.array(losses),
        all_hypothesis,
        theta_0,
        theta_1
    )
========================================================================================
def St_GD_LR_1var(X, y, alpha, max_epochs, grad_tol=0.001, cost_tol=0.001):
    X = np.asarray(X, dtype=float).ravel()
    y = np.asarray(y, dtype=float).ravel()
    m = len(X)

    theta_0, theta_1 = 0.0, 0.0
    all_theta_0, all_theta_1, losses = [], [], []
    previous_cost = None
    converged_epochs = max_epochs

    for epoch in range(max_epochs):
        np.random.seed(101)                  
        indices = np.random.permutation(m)

        for idx in indices:
            error = (theta_0 + theta_1 * X[idx]) - y[idx]
            grad_0 = error
            grad_1 = error * X[idx]

            # Save parameters and loss for every stochastic update
            all_theta_0.append(theta_0)
            all_theta_1.append(theta_1)
            losses.append(0.5 * error**2)

            theta_0 -= alpha * grad_0
            theta_1 -= alpha * grad_1

        # Cost and gradient of the LAST sample in the epoch
        epoch_cost = 0.5 * error**2
        grad_vec = np.array([[grad_0], [grad_1]])
        grad_norm = np.linalg.norm(grad_vec)

        print(f"****************** Epoch {epoch} ******************\n")
        print(f"Cost = {epoch_cost}\n")
        print(f"Gradient Vector:\n{grad_vec}\n")
        print(f"Gradient Vector Norm:\n{grad_norm}\n")
        print(f"theta_0_new : {theta_0}")
        print(f"theta_1_new : {theta_1}\n")

        # Convergence checks
        if grad_norm < grad_tol:
            converged_epochs = epoch + 1
            break
        if previous_cost is not None and abs(previous_cost - epoch_cost) < cost_tol:
            converged_epochs = epoch + 1
            break
        previous_cost = epoch_cost

    print(f"Gradient Descent converged after {converged_epochs} epochs\n")
    print("****************** Training Report ******************\n")
    print(f"theta_0_Opt : {theta_0}")
    print(f"theta_1_Opt : {theta_1}\n")
    print(f"Cost = {epoch_cost}")

    return (np.array(all_theta_0), np.array(all_theta_1), np.array(losses),
            theta_0, theta_1)
========================================================================================

def Mini_Batch_GD_LR_1var(X, y, alpha, max_epochs, batch_size=5,
                          grad_tol=0.001, cost_tol=0.001):
    X = np.asarray(X, dtype=float).ravel()
    y = np.asarray(y, dtype=float).ravel()
    m = len(X)

    theta_0, theta_1 = 0.0, 0.0
    all_theta_0, all_theta_1, losses = [], [], []
    all_hypothesis = []
    previous_cost = None
    converged_epochs = max_epochs

    n_batches = max(1, m // batch_size)       # full batches only

    for epoch in range(max_epochs):
        np.random.seed(101)                    # same order every epoch
        indices = np.random.permutation(m)

        for b in range(n_batches):
            start = b * batch_size
            # last batch absorbs the leftover samples
            end = m if b == n_batches - 1 else start + batch_size
            batch_idx = indices[start:end]
            xb, yb = X[batch_idx], y[batch_idx]

            error = (theta_0 + theta_1 * xb) - yb
            grad_0 = np.mean(error)
            grad_1 = np.mean(error * xb)
            batch_loss = np.sum(error**2) / (2 * len(batch_idx))

            all_theta_0.append(theta_0)
            all_theta_1.append(theta_1)
            losses.append(batch_loss)

            # thetas as they were when the last gradient was computed
            rep_theta_0, rep_theta_1 = theta_0, theta_1

            theta_0 -= alpha * grad_0
            theta_1 -= alpha * grad_1

        all_hypothesis.append(theta_0 + theta_1 * X)

        # Cost of the LAST mini-batch, scaled by the dataset size m
        epoch_cost = np.sum(error**2) / (2 * m)
        grad_vec = np.array([[grad_0], [grad_1]])
        grad_norm = np.linalg.norm(grad_vec)

        print(f"****************** Epoch {epoch} ******************\n")
        print(f"Cost = {epoch_cost}\n")
        print(f"Gradient Vector:\n{grad_vec}\n")
        print(f"Gradient Vector Norm:\n{grad_norm}\n")
        print(f"theta_0_new : {rep_theta_0}")
        print(f"theta_1_new : {rep_theta_1}\n")

        if grad_norm < grad_tol:
            converged_epochs = epoch + 1
            break
        if previous_cost is not None and abs(previous_cost - epoch_cost) < cost_tol:
            converged_epochs = epoch + 1
            break
        previous_cost = epoch_cost

    print("****************** Training Report ******************\n")
    print(f"Gradient Descent converged after {converged_epochs} epochs\n")
    print(f"theta_0_Opt : {rep_theta_0}")
    print(f"theta_1_Opt : {rep_theta_1}\n")
    print(f"Cost = {epoch_cost}")

    return (np.array(all_theta_0), np.array(all_theta_1), np.array(losses),
            rep_theta_0, rep_theta_1, all_hypothesis)