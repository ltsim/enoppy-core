#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Helper functions from ``_rwco_2020_legacy``."""

import numpy as np
from scipy.optimize import fminbound


def OBJ11(x: np.ndarray, n: int) -> float:
    """Objective function for the pressure vessel design (case 11)."""
    a = x[0]
    b = x[1]
    c = x[2]
    e = x[3]
    l1 = x[5]
    Zmax = 99.9999
    P = 100
    if n == 1:

        def fhd(z: float) -> float:
            return float(
                P
                * b
                * np.sin(
                    np.arccos((a**2 + (l1 - z) ** 2 + e**2 - b**2) / (2 * a * np.sqrt((l1 - z) ** 2 + e**2)))
                    + np.arccos((b**2 + (l1 - z) ** 2 + e**2 - a**2) / (2 * b * np.sqrt((l1 - z) ** 2 + e**2)))
                )
                / (2 * c * np.cos(np.arccos((a**2 + (l1 - z) ** 2 + e**2 - b**2) / (2 * a * np.sqrt((l1 - z) ** 2 + e**2))) + np.arctan(e / (l1 - z))))
            )

        fhd_func = fhd
    else:

        def fhd(z: float) -> float:
            return -float(
                (
                    P
                    * b
                    * np.sin(
                        np.arccos((a**2 + (l1 - z) ** 2 + e**2 - b**2) / (2 * a * np.sqrt((l1 - z) ** 2 + e**2)))
                        + np.arccos((b**2 + (l1 - z) ** 2 + e**2 - a**2) / (2 * b * np.sqrt((l1 - z) ** 2 + e**2)))
                    )
                )
                / (2 * c * np.cos(np.arccos((a**2 + (l1 - z) ** 2 + e**2 - b**2) / (2 * a * np.sqrt((l1 - z) ** 2 + e**2))) + np.arctan(e / (l1 - z))))
            )

        fhd_func = fhd
    return float(fminbound(fhd_func, 0, Zmax))


# Unported problems, kept as commented-out code from the original module.
#
# def robot_gripper_problem(x):  ## Not done
#     ### Robot gripper problem
#     out = constant.benchmark_function(24)
#     D, g, h, xmin, xmax = out["D"], out["g"], out["h"], out["xmin"], out["xmax"]
#
#     a = x[0]
#     b = x[1]
#     c = x[2]
#     e = x[3]
#     ff = x[4]
#     l = x[5]
#     delta = x[6]
#
#     Ymin = 50
#     Ymax = 100
#     YG = 150
#     Zmax = 99.9999
#     P = 100
#     alpha_0 = np.arccos((a ** 2 + l ** 2 + e ** 2 - b ** 2) / (2 * a * np.sqrt(l ** 2 + e ** 2))) + np.arctan(e / l)
#     beta_0 = np.arccos((b ** 2 + l ** 2 + e ** 2 - a ** 2) / (2 * b * np.sqrt(l ** 2 + e ** 2))) - np.arctan(e / l)
#     alpha_m = np.arccos((a ** 2 + (l - Zmax) ** 2 + e ** 2 - b ** 2) / (2 * a * np.sqrt((l - Zmax) ** 2 + e ** 2))) + np.arctan(e / (l - Zmax))
#     beta_m = np.arccos((b ** 2 + (l - Zmax) ** 2 + e ** 2 - a ** 2) / (2 * b * np.sqrt((l - Zmax) ** 2 + e ** 2))) - np.arctan(e / (l - Zmax))
#     ## objective function
#     fx = np.zeros(D)
#     for i in range(0, D):
#         fx[i] = -1 * OBJ11(x, 2) + OBJ11(x, 1)
#     ## constraints
#     Yxmin = 2 * (e + ff + c * np.sin(beta_m + delta))
#     Yxmax = 2 * (e + ff + c * np.sin(beta_0 + delta))
#     gx = np.zeros(g)
#     gx[0] = Yxmin - Ymin
#     gx[1] = -Yxmin
#     gx[2] = Ymax - Yxmax
#     gx[3] = Yxmax - YG
#     gx[4] = l ** 2 + e ** 2 - (a + b) ** 2
#     gx[5] = b ** 2 - (a - e) ** 2 - (l - Zmax) ** 2
#     gx[6] = Zmax - l
#     hx = 0
#     tt = np.int(np.imag(fx[0]) != 0)
#     fx[tt] = 1e4
#     tt = np.int(np.imag(gx[0]) != 0)
#     gx[tt] = 1e4
#     return fx, gx, hx


# def hydro_static_thrust_bearing_design_problem(x):
#     ## Hydro-static thrust bearing design problem
#     out = constant.benchmark_function(25)
#     D, g, h, xmin, xmax = out["D"], out["g"], out["h"], out["xmin"], out["xmax"]
#
#     R = x[0]
#     Ro = x[1]
#     mu = x[2]
#     Q = x[3]
#     gamma = 0.0307
#     C = 0.5
#     n = -3.55
#     C1 = 10.04
#     Ws = 101000
#     Pmax = 1000
#     delTmax = 50
#     hmin = 0.001
#     gg = 386.4
#     N = 750
#     P = (np.log10(np.log10(8.122 * 1e6 * mu + 0.8)) - C1) / n
#     delT = 2 * (10 ** P - 560)
#     Ef = 9336 * Q * gamma * C * delT
#     h = (2 * np.pi * N / 60) ** 2 * 2 * np.pi * mu / Ef * (R ** 4 / 4 - Ro ** 4 / 4) - 1e-5
#     Po = (6 * mu * Q / (np.pi * h ** 3)) * np.log(R / Ro)
#     W = np.pi * Po / 2 * (R ** 2 - Ro ** 2) / (np.log(R / Ro) - 1e-5)
#     ##  objective function
#     fx = (Q * Po / 0.7 + Ef) / 12
#     ##  constraints
#     gx = np.zeros(g)
#     hx = 0
#     gx[0] = Ws - W
#     gx[1] = Po - Pmax
#     gx[2] = delT - delTmax
#     gx[3] = hmin - h
#     gx[4] = Ro - R
#     gx[5] = gamma / (gg * Po) * (Q / (2 * np.pi * R * h)) - 0.001
#     gx[6] = W / (np.pi * (R ** 2 - Ro ** 2) + 1e-5) - 5000
#     return fx, gx, hx
# p24 = RGP = robot_gripper_problem
# p25 = HSTBDP = hydro_static_thrust_bearing_design_problem
