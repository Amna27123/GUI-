# Legacy Code Version
#
# def compute_stats(file):
#     total = 0
#     sum_val = 0
#     average = 0
#     minimum = 0
#     maximum = 0
#
#     try:
#         with open(file, "r") as f:
#             line = f.readline().strip()
#             first_line = int(line)
#
#             minimum = first_line
#             maximum = first_line
#
#             while line:
#                 num = int(line)
#
#                 total += 1
#                 sum_val += num
#
#                 if minimum > num:
#                     minimum = num
#
#                 if maximum < num:
#                     maximum = num
#
#                 line = f.readline().strip()
#
#         print("Total =", total)
#         print("Summation =", sum_val)
#         print("Average =", round(sum_val / total))
#         print("Minimum =", minimum)
#         print("Maximum =", maximum)
#
#     except Exception as e:
#         print("Error:", e)
#
#
# # Main program
# compute_stats("random_nums.txt")
# Refactored Code
class ComputeStatistics:

    def __init__(self, file):
        self.file = file

    def read_int(self):
        data = []
        try:
            with open(self.file, "r") as f:
                for line in f:
                    line = line.strip()
                    if line != "":
                        data.append(int(line))
        except Exception as e:
            print("Error:", e)
        return data

    def count(self):
        data = self.read_int()
        return len(data)

    def summation(self):
        data = self.read_int()
        sum_val = 0
        for x in data:
            sum_val += x
        return sum_val

    def average(self):
        data = self.read_int()
        if len(data) == 0:
            return 0
        return sum(data) / len(data)

    def minimum(self):
        data = self.read_int()
        if len(data) == 0:
            return 0
        return min(data)

    def maximum(self):
        data = self.read_int()
        if len(data) == 0:
            return 0
        return max(data)


file = "random_nums.txt"

cs = ComputeStatistics(file)

print("Values:", cs.read_int())
print("Total values:", cs.count())
print("Summation:", cs.summation())
print("Average:", cs.average())
print("Minimum:", cs.minimum())
print("Maximum:", cs.maximum())