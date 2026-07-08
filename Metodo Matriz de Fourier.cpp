#include <iostream>
#include <vector>
#include <complex>
#include <cmath>

using namespace std;

const double PI = acos(-1.0);

int main() {
    int N = 16; // Numero de puntos de la señal

    vector<double> x(N);

// Creamos la función seno(x)
    for (int n = 0; n < N; n++) {
        double t = 2.0 * PI * n / N;
        x[n] = sin(t);
    }

// Creamos la Matriz de Fourier F
    vector<vector<complex<double>>> F(N, vector<complex<double>>(N));

    for (int k = 0; k < N; k++) {
        for (int n = 0; n < N; n++) {
            double angle = -2.0 * PI * k * n / N;
            F[k][n] = (1.0 / sqrt(N)) * complex<double>(cos(angle), sin(angle));
        }
    }

    // Calculamos X = F x
    vector<complex<double>> X(N, complex<double>(0.0, 0.0));

    for (int k = 0; k < N; k++) {
        for (int n = 0; n < N; n++) {
            X[k] += F[k][n] * x[n];
        }
    }

// Mostrar la señal original
    cout << "Señal original x[n] = sin(2*pi*n/N):\n";
    for (int n = 0; n < N; n++) {
        cout << "x[" << n << "] = " << x[n] << endl;
    }

// Mostramos los coeficientes de Fourier
    cout << "\nCoeficientes de Fourier X[k]:\n";
    for (int k = 0; k < N; k++) {
        cout << "X[" << k << "] = " << X[k]
             << " | Magnitud = " << abs(X[k]) << endl;
    }

    return 0;
}