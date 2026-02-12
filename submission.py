"""
MATH 170 - Lab 03: Solving Linear Systems
Spring 2026

Instructions:
1. Translate word problems into matrix equations
2. Use np.linalg.solve to find solutions
3. Verify solutions using A @ x and residuals

Reminder: Use np.linalg.solve(A, b), not np.linalg.inv(A) @ b.
"""

import numpy as np


def solve_blend(price1, price2, target_price, total_weight):
    """
    Solve a mixing/blending problem.

    Find amounts of two ingredients to mix to achieve a target price.

    The system:
        price1 * x + price2 * y = target_price * total_weight  (price constraint)
        x + y = total_weight                                    (weight constraint)

    Parameters
    ----------
    price1 : float
        Price per unit of first ingredient
    price2 : float
        Price per unit of second ingredient
    target_price : float
        Desired average price per unit
    total_weight : float
        Total weight of the mixture

    Returns
    -------
    tuple
        (amount1, amount2) - amounts of each ingredient

    Examples
    --------
    >>> solve_blend(8.0, 12.0, 9.5, 100.0)
    (62.5, 37.5)
    """
    # TODO:
    # 1) Build the 2x2 matrix A and vector b from the constraints in the docstring
    # 2) Solve with np.linalg.solve
    # 3) Return the two amounts

    return None, None  # Replace with your code


def solve_traffic(inflows, outflows, known, n_roads):
    """
    Solve a small traffic flow problem using conservation.

    In the Week 05 lecture, traffic problems come from conservation:
        flow in = flow out.

    To keep this lab focused on setting up and solving Ax = b (rather than
    graph data structures), we use a simple system-level model:

    - There are n_roads unknown road flows x0, x1, ..., x_{n_roads-1}
    - total_inflow  = sum(inflows.values())
    - total_outflow = sum(outflows.values())
    - totals must match (raise ValueError if not)
    - conservation gives: x0 + x1 + ... + x_{n-1} = total_inflow
    - measured flows are provided by `known`, adding equations like x_k = value

    Note: For a unique solution you need n_roads independent equations. In this
    model, that means 1 conservation equation plus (n_roads - 1) measured flows.

    Parameters
    ----------
    inflows : dict
        {label: inflow_amount} for external inflows (only the total is used)
    outflows : dict
        {label: outflow_amount} for external outflows (only the total is used)
    known : dict
        {road_index: flow_value} for measured road flows
    n_roads : int
        Total number of road segments

    Returns
    -------
    np.ndarray
        Flow values for all road segments

    Raises
    ------
    ValueError
        If totals are inconsistent, known indices are invalid, or the system
        is not uniquely determined by this simplified model.

    Examples
    --------
    >>> solve_traffic({0: 100}, {1: 100}, {0: 40}, 2)
    array([40., 60.])
    """
    # TODO:
    # 1) Compute total_inflow and total_outflow from the dicts
    # 2) Validate inputs (raise ValueError — see docstring for the three cases)
    # 3) Build the n x n matrix A and vector b
    # 4) Solve with np.linalg.solve and return the result

    return None  # Replace with your code


def residual_norm(A, x, b):
    """
    Compute the residual norm ||Ax - b||.

    The residual measures how well x solves the system Ax = b.
    A smaller residual means a more accurate solution.

    Parameters
    ----------
    A : np.ndarray
        Coefficient matrix (n x n)
    x : np.ndarray
        Solution vector (n,)
    b : np.ndarray
        Right-hand side vector (n,)

    Returns
    -------
    float
        The 2-norm of the residual vector (Ax - b)

    Examples
    --------
    >>> A = np.array([[1, 0], [0, 1]])
    >>> x = np.array([1, 2])
    >>> b = np.array([1, 2])
    >>> residual_norm(A, x, b)
    0.0
    """
    # TODO: Compute the residual and return its norm

    return None  # Replace with your code
