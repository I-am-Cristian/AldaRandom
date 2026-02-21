import matplotlib.pyplot as plt

# pega los resultados aquí
input_sizes = [100, 200, 500, 1000, 2000]

bubble = [0.0005699999965145253, 0.0016524000020581298, 0.014764400002604816, 0.05758770000102231, 0.2324640000006184 ]
selection = [0.0002007000002777204, 0.00074970000423491, 0.005912400003580842, 0.027440099998784717, 0.10138739999820245]
insertion = [0.00019969999993918464, 0.0007848000022931956, 0.007295399998838548, 0.023707200001808815, 0.09927259999676608]
merge = [0.0001401999979862012, 0.0002989999993587844, 0.0010781999953906052, 0.001828599997679703, 0.00450519999867538]
quick = [0.00012070000229869038, 0.00042380000377306715, 0.000814300001366064, 0.0016040999980759807, 0.003177200000209268]


plt.plot(input_sizes, bubble, label="Bubble Sort")

plt.plot(input_sizes, selection, label="Selection Sort")

plt.plot(input_sizes, insertion, label="Insertion Sort")

plt.plot(input_sizes, merge, label="Merge Sort")

plt.plot(input_sizes, quick, label="Quick Sort")


plt.xlabel("Input Size")

plt.ylabel("Time (seconds)")

plt.title("Sorting Algorithm Comparison")

plt.legend()

plt.show()