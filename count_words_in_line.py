import sys
from pyspark import SparkContext, SparkConf

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: count_words_in_line <input_folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("count_words_in_line")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("hdfs://" + sys.argv[1])

    lines = text_file.map(lambda line: (line, len(line.split())))

    longest = lines.reduce(
        lambda a, b: a if a[1] >= b[1] else b
    )

    print("--------------------------------------------")
    print("Line:", longest[0])
    print("Number of words:", longest[1])
    print("--------------------------------------------")
