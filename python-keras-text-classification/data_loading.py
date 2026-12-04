import pandas as pd
from sklearn.model_selection import train_test_split

filepath_dict = {
    "yelp": "data/sentiment_analysis/yelp_labelled.txt",
    "amazon": "data/sentiment_analysis/amazon_cells_labelled.txt",
    "imdb": "data/sentiment_analysis/imdb_labelled.txt",
}


def load_data():
    df_list = []
    for source, filepath in filepath_dict.items():
        df = pd.read_csv(filepath, names=["sentence", "label"], sep="\t")
        df["source"] = source  # Add another column filled with the source name
        df_list.append(df)
    return pd.concat(df_list)


def split_source(df, source="yelp"):
    df_source = df[df["source"] == source]
    sentences = df_source["sentence"].values
    y = df_source["label"].values
    return train_test_split(sentences, y, test_size=0.25, random_state=1000)


if __name__ == "__main__":
    df = load_data()
    print(df.iloc[0])
