import matplotlib.pyplot as plt

input_sizes = [100, 1000, 5000, 10000]

bubble = [0.00198820000014166, 0.12023249999992913, 1.8707193000000188, 5.831041699999787]
selection = [0.00040089999993142555, 0.13221629999998186, 0.5715672000001177, 2.7178036999998767]
insertion =  [0.00034199999981865403, 0.0449149999999463, 0.5890237999997225, 2.9753857000000608]
merge = [0.0003245999996579485, 0.0035539000000426313, 0.01207269999986238, 0.026618299999881856]
quick = [0.000294300000405201, 0.0027817999998660525, 0.00945659999979398, 0.02010759999984657]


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