#!/usr/bin/env python3
import json

with open('/app/auto-mcp-upload/data/5041/packages/mcp/package.json', 'r') as f:
    data = json.load(f)

data['name'] = '@iflow-mcp/kubb-labs-mcp'
data['bin'] = {'iflow-mcp-kubb-labs-mcp': 'bin/kubb-mcp.cjs'}
data['dependencies']['@kubb/core'] = '4.21.2'
data['dependencies']['@kubb/react-fabric'] = '0.12.11'

with open('/app/auto-mcp-upload/data/5041/packages/mcp/package.json', 'w') as f:
    json.dump(data, f, indent=2)

print("Package.json modified successfully")