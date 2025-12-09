class DisjointSetForest:

    def __init__(self, nodes):
        self._parent = {node: node for node in nodes}
        self._rank = {node: 0 for node in nodes}

    def find(self, u):
        """Find the representative of the set containing u."""
        if self._parent[u] != u:
            self._parent[u] = self.find(self._parent[u])
        return self._parent[u]

    def union(self, u, v):
        """Union the sets containing u and v."""
        u_root = self.find(u)
        v_root = self.find(v)

        if u_root == v_root:
            return

        if self._rank[u_root] < self._rank[v_root]:
            self._parent[u_root] = v_root
        elif self._rank[u_root] > self._rank[v_root]:
            self._parent[v_root] = u_root
        else:
            self._parent[v_root] = u_root
            self._rank[u_root] += 1


def slc(graph, d, k):
    nodes = list(graph.nodes)
    edges = []
    for edge in graph.edges:
        distance = d(edge)
        edges.append((distance, edge))
    
    edges.sort(key=lambda x: x[0])
    
    dsf = DisjointSetForest(nodes)
    
    n = len(nodes)
    edges_to_add = n - k
    edges_added = 0
    
    for distance, edge in edges:
        u, v = edge
        if dsf.find(u) != dsf.find(v):
            dsf.union(u, v)
            edges_added += 1
            if edges_added == edges_to_add:
                break
    
    clusters = {}
    for node in nodes:
        root = dsf.find(node)
        if root not in clusters:
            clusters[root] = set()
        clusters[root].add(node)
    
    return frozenset(frozenset(cluster) for cluster in clusters.values())
