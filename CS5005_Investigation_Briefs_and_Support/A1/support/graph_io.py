"""CS5005 graph input and verification helpers. No assigned graph algorithm."""

def build_directed(n, edges):
    """Prepare sorted adjacency lists OUTSIDE algorithm measurement."""
    if type(n) is not int or n < 1:
        raise ValueError('n must be a positive integer')
    seen=set();adj=[[] for _ in range(n)]
    for edge in edges:
        if len(edge)!=2:
            raise ValueError('edge must have two endpoints')
        u,v=edge
        if type(u) is not int or type(v) is not int or not (0<=u<n and 0<=v<n) or u==v:
            raise ValueError('invalid endpoint or self-loop')
        if (u,v) in seen:
            raise ValueError('duplicate directed edge')
        seen.add((u,v));adj[u].append(v)
    for neighbours in adj:
        neighbours.sort()
    return adj

def validate_stream(n, events):
    """Validate ONCE outside measurements; adds are distinct undirected edges."""
    if type(n) is not int or n < 1:
        raise ValueError('n must be positive')
    seen=set()
    for event in events:
        if len(event)!=3 or event[0] not in ('add','query'):
            raise ValueError('expected [add/query,u,v]')
        kind,u,v=event
        if type(u) is not int or type(v) is not int or not (0<=u<n and 0<=v<n):
            raise ValueError('invalid endpoint')
        if kind=='add':
            if u==v:raise ValueError('self-loop addition')
            edge=tuple(sorted((u,v)))
            if edge in seen:raise ValueError('duplicate undirected edge')
            seen.add(edge)
    return True

def verify_topological(adj, order):
    n=len(adj)
    if len(order)!=n or set(order)!=set(range(n)):
        return False
    position={v:i for i,v in enumerate(order)}
    return all(position[u]<position[v] for u in range(n) for v in adj[u])

def partition_labels(groups, n):
    """Normalize arbitrary component labels; perform outside measurements."""
    labels=[None]*n
    for group in groups:
        group=list(group)
        if not group:raise ValueError('empty component')
        representative=min(group)
        for v in group:
            if type(v) is not int or not 0<=v<n or labels[v] is not None:
                raise ValueError('invalid or repeated vertex')
            labels[v]=representative
    if any(v is None for v in labels):raise ValueError('missing vertex')
    return labels

def verify_scc(adj, groups):
    """Independent mutual-reachability check, outside algorithm measurement."""
    try:labels=partition_labels(groups,len(adj))
    except (ValueError,TypeError):return False
    reach=[]
    for start in range(len(adj)):
        seen={start};todo=[start]
        while todo:
            u=todo.pop()
            for v in adj[u]:
                if v not in seen:seen.add(v);todo.append(v)
        reach.append(seen)
    return all((labels[u]==labels[v]) == (v in reach[u] and u in reach[v])
               for u in range(len(adj)) for v in range(len(adj)))
