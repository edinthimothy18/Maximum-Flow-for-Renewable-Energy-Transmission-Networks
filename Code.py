import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# App title
st.set_page_config(page_title="Renewable Energy Transmission Network Flow Calculator", layout="wide")
st.title("⚡ Renewable Energy Transmission Network Flow Calculator")

# Session state setup
if "G" not in st.session_state:
    st.session_state.G = nx.DiGraph()
if "source" not in st.session_state:
    st.session_state.source = None
if "sink" not in st.session_state:
    st.session_state.sink = None

# Sidebar controls
st.sidebar.header("🧩 Network Controls")

# Add node
new_node = st.sidebar.text_input("Add Node (enter name):")
if st.sidebar.button("Add Node"):
    if new_node:
        st.session_state.G.add_node(new_node)
        st.sidebar.success(f"Node '{new_node}' added successfully!")

# Add edge
st.sidebar.subheader("Add Edge (with capacity)")
u = st.sidebar.text_input("From Node:")
v = st.sidebar.text_input("To Node:")
cap = st.sidebar.number_input("Capacity (MW):", min_value=1.0, step=0.5)

if st.sidebar.button("Add Edge"):
    if u in st.session_state.G and v in st.session_state.G:
        st.session_state.G.add_edge(u, v, capacity=cap)
        st.sidebar.success(f"Edge {u} → {v} with {cap} MW added!")
    else:
        st.sidebar.error("Both nodes must exist before adding an edge.")

# Set source and sink
st.sidebar.subheader("Set Source and Sink")
source = st.sidebar.selectbox("Select Source Node", [""] + list(st.session_state.G.nodes))
sink = st.sidebar.selectbox("Select Sink Node", [""] + list(st.session_state.G.nodes))

if st.sidebar.button("Set Source"):
    if source:
        st.session_state.source = source
        st.sidebar.success(f"Source set to '{source}'")

if st.sidebar.button("Set Sink"):
    if sink:
        st.session_state.sink = sink
        st.sidebar.success(f"Sink set to '{sink}'")

# Reset network
if st.sidebar.button("Reset Network"):
    st.session_state.G.clear()
    st.session_state.source = None
    st.session_state.sink = None
    st.sidebar.warning("Network reset!")

# Display the network graph
st.subheader("🔗 Network Visualization")

if len(st.session_state.G.nodes) > 0:
    pos = nx.spring_layout(st.session_state.G, seed=42)
    edge_labels = nx.get_edge_attributes(st.session_state.G, "capacity")

    plt.figure(figsize=(6, 4))
    node_colors = []
    for n in st.session_state.G.nodes:
        if n == st.session_state.source:
            node_colors.append("green")
        elif n == st.session_state.sink:
            node_colors.append("red")
        else:
            node_colors.append("skyblue")

    nx.draw(st.session_state.G, pos, with_labels=True, node_color=node_colors, node_size=1500, arrows=True)
    nx.draw_networkx_edge_labels(st.session_state.G, pos, edge_labels=edge_labels)
    st.pyplot(plt)

# Compute max flow
if st.button("Calculate Maximum Flow"):
    if st.session_state.source and st.session_state.sink:
        flow_value, flow_dict = nx.maximum_flow(st.session_state.G, st.session_state.source, st.session_state.sink)
        st.success(f"✅ Maximum flow: {flow_value} MW")

        st.subheader("📊 Results")
        st.markdown(f"**Maximum Flow:** {flow_value} MW")
        st.markdown("**Network Analysis:**")
        st.markdown(f"- Source: `{st.session_state.source}`")
        st.markdown(f"- Sink: `{st.session_state.sink}`")
        st.markdown(f"- Total Nodes: `{st.session_state.G.number_of_nodes()}`")
        st.markdown(f"- Total Edges: `{st.session_state.G.number_of_edges()}`")
        st.markdown(f"- Maximum Transmission Capacity: `{flow_value} MW`")
    else:
        st.warning("Please set both Source and Sink nodes before calculating flow.")
