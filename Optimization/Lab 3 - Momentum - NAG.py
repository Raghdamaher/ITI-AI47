def gd_variant(X, y, alpha, max_epochs, gamma=0.0, nesterov=False,
               grad_tol=0.001, cost_tol=0.001):

    X = np.asarray(X, dtype=float).ravel()
    y = np.asarray(y, dtype=float).ravel()
    m = len(X)

    t0, t1 = 0.0, 0.0
    v0, v1 = 0.0, 0.0

    T0, T1, costs, hyps = [], [], [], []
    prev_cost = None

    for epoch in range(max_epochs):

        # Calculate look-ahead point for NAG
        if nesterov:
            t0_tmp = t0 - gamma * v0
            t1_tmp = t1 - gamma * v1
        else:
            t0_tmp, t1_tmp = t0, t1

        # Calculate hypothesis
        h = t0_tmp + t1_tmp * X

        # Calculate error and cost
        err = h - y
        cost = np.sum(err ** 2) / (2 * m)

        # Calculate gradients
        g0 = np.mean(err)
        g1 = np.mean(err * X)

        gradient = np.array([[g0], [g1]])
        grad_norm = np.linalg.norm(gradient)

        # Store results
        T0.append(t0)
        T1.append(t1)
        costs.append(cost)
        hyps.append(h.copy())

        # Print iteration details
        print("*" * 18, f"Iteration {epoch}", "*" * 18)

        print("\nh(x):")
        print(h)

        print("\nError Vector:")
        print(err)

        print("\nj =", cost)

        print("\nGradient Vector:")
        print(gradient)

        print("\nGradient Vector Norm:")
        print(grad_norm)

        # Check gradient convergence BEFORE updating theta
        if grad_norm < grad_tol:
            print("\nGradient convergence reached!")
            break

        # Check cost convergence BEFORE updating theta
        if prev_cost is not None and abs(prev_cost - cost) < cost_tol:
            print("\nCost convergence reached!")
            break

        prev_cost = cost

        # Update velocity
        v0 = gamma * v0 + alpha * g0
        v1 = gamma * v1 + alpha * g1

        print("\nv_0 :", v0)
        print("v_1 :", v1)

        # Update theta
        t0 -= v0
        t1 -= v1

        print("\ntheta_0_new :", t0)
        print("theta_1_new :", t1)

    # Calculate final results
    final_h = t0 + t1 * X
    final_error = final_h - y
    final_cost = np.sum(final_error ** 2) / (2 * m)

    # Training report
    print("\n" + "*" * 18 + " Training Report " + "*" * 18)

    print(f"\nGradient Descent converged after {len(costs)} epochs")

    print("\ntheta_0_Opt :", t0)
    print("theta_1_Opt :", t1)

    print("\nError Vector:")
    print(final_error)

    print("\nCost =", final_cost)

    print("\nh(x) = y_predict:")
    print(final_h)

    print("\ny_actual:")
    print(y)

    return (
        np.array(T0),
        np.array(T1),
        np.array(costs),
        np.array(hyps),
        t0,
        t1
    )