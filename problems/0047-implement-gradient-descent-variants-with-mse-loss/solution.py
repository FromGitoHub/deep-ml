import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    alpha = learning_rate 
    m, n = X.shape
    y = y.reshape(-1, 1)  
    theta = np.array(weights).reshape(-1, 1)
    if (method == 'batch'):
        for i in range(n_epochs):
            gradient = (2/m)*X.T @ ( X @ theta - y)
            theta = theta - alpha * gradient

        return theta.flatten()
    
    elif (method == 'stochastic'):
        for i in range(n_epochs):
            for i in range(m):
                xi = X[i:i+1]
                yi = y[i:i+1]
                gradient = 2*xi.T @ ( xi @ theta - yi)
                theta = theta - alpha * gradient

        return theta.flatten()

    else:
        for i in range(n_epochs):
            for i in range(m//batch_size):
                x_b = X[batch_size*i : batch_size*(i+1)]
                y_b = y[batch_size*i : batch_size*(i+1)]
                gradient = (2/batch_size)*x_b.T @ ( x_b @ theta - y_b)
                theta = theta - alpha * gradient
            x_b = X[batch_size*(m//batch_size) : batch_size*(m//batch_size) + (m%batch_size)]
            y_b = y[batch_size*(m//batch_size) : batch_size*(m//batch_size) + (m%batch_size)]
            if len(y_b) > 0 :
                gradient = (2/len(x_b))*x_b.T @ ( x_b @ theta - y_b)
                theta = theta - alpha * gradient

        return theta.flatten()

    pass

    
    