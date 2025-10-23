from utils import measure_time
import matplotlib.pyplot as plt

def main():
    sizes = [100, 500, 1000, 5000, 10000, 50000, 100000]
    times = []
    # complete code

    # Plot
    plt.plot(sizes, times, marker='o')
    plt.title("Sum of Array - Running Time vs Input Size")
    plt.xlabel("Array Size (n)")
    plt.ylabel("Average Execution Time (seconds)")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()