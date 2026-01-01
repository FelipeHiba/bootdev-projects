#!/usr/bin/env python3

import argparse
import json
import os
import string

from nltk.stem import PorterStemmer

# Get the directory where the script is located
base_path = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(base_path, "../data/movies.json")
txt_path = os.path.join(base_path, "../data/sopwords.txt")


with open(json_path) as json_data:
    data = json.load(json_data)

with open(txt_path) as words:
    stop_words = words.read().splitlines()

table = str.maketrans("", "", string.punctuation)
stemmer = PorterStemmer()


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    matches = []
    if args.command == "search":
        print("Searching for:", args.query)
        query_tokens = args.query.lower().translate(table).split()
        q_tokens_no_stop = list(set(query_tokens) - set(stop_words))
        q_tokens_final = [stemmer.stem(token) for token in q_tokens_no_stop]
        for movie in data.get("movies", []):
            new_t = movie["title"].lower().translate(table)
            if any(query_word in new_t for query_word in q_tokens_final):
                matches.append(movie)

        matches.sort(key=lambda x: x["id"], reverse=False)
        aux = matches[:5]
        for i, movie in enumerate(aux, 1):
            print(f"{i}. {movie['title']}")


if __name__ == "__main__":
    main()
