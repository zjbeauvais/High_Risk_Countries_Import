import get_restrictions as get
import graph

def main():
    filtered = get.restrictions()
    graph.graph_call(filtered)
