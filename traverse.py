def traverse(starts, visit, neighbors):
	pending = deque(starts)
	seen = set(starts)
	pathTo = {start: [start] for start in starts}
	while pending:
		node = pending.popleft() # pop for dfs
		visit(node)
		for neighbor in neighbors(node):
			if neighbor not in seen:
				pending.append(neighbor)
				seen.add(neighbor)
				pathTo[neighbor] = pathTo[node] + [neighbor]
	return pathTo