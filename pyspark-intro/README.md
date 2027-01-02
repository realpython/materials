# First Steps With PySpark and Big Data Processing

This folder contains the sample code for the Real Python tutorial [First Steps With PySpark and Big Data Processing](https://realpython.com/pyspark-intro/).

## Setup

The scripts expect PySpark 4.3 on Python 3.11 or later with Java 17 or later installed. The quickest way to get all of that is the Jupyter Docker image that the tutorial uses:

```sh
$ docker run -p 8888:8888 quay.io/jupyter/pyspark-notebook:spark-4.3.0
```

If you already have Java, you can install PySpark into a virtual environment instead:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The Spark examples read `/usr/share/doc/python3/copyright`, which exists inside the Docker image. On your own machine, point `textFile()` and `spark.read.text()` at any text file you have.

## Usage

Run the pure Python warm-up:

```sh
(venv) $ python functional_basics.py
```

Run the PySpark examples with `python`, or with `spark-submit` as the tutorial shows:

```sh
(venv) $ python hello_world.py
(venv) $ python rdd_basics.py
(venv) $ python dataframe_hello.py
(venv) $ spark-submit save_results.py
```

`save_results.py` writes its counts to `results.txt` in the current folder.
