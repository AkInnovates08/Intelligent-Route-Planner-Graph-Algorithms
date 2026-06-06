import streamlit as st
import graphviz
from src.graph import Graph
from src.algorithms import dijkstra, run_bfs, run_dfs

# Configure Streamlit layout with an enterprise wide presentation
st.set_page_config(page_title="Intelligent Route Planner", layout="wide", page_icon=None)

# Inject Professional CSS to override text colors, backgrounds, and container properties
st.markdown("""
    <style>
    /* Global Background and Typography Overrides */
    [data-testid="stAppViewContainer"] {
        background-color: #F8FAFC;
    }
    
    /* Elegant Top Navigation Header Bar Container */
    .enterprise-navbar {
        background: linear-gradient(135deg, #1E3A8A 0%, #0F172A 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    .navbar-title {
        color: #FFFFFF;
        font-size: 1.8rem;
        font-weight: 700;
        letter-spacing: -0.025em;
        margin: 0;
    }
    .navbar-subtitle {
        color: #93C5FD;
        font-size: 0.9rem;
        font-weight: 400;
        margin-top: 0.25rem;
    }

    /* Professional Structural Cards */
    .dashboard-card {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 1.5rem;
        border: 1px solid #E2E8F0;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
        margin-bottom: 1.5rem;
    }
    .card-header {
        font-size: 1.2rem;
        font-weight: 600;
        color: #0F172A;
        border-bottom: 1px solid #F1F5F9;
        padding-bottom: 0.75rem;
        margin-bottom: 1.25rem;
    }

    /* Metric Layout Designs */
    .kpi-container {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 1rem 1.25rem;
        border-top: 4px solid #2563EB;
    }
    .kpi-container.time-variant {
        border-top-color: #10B981;
    }
    .kpi-label {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #64748B;
        font-weight: 600;
    }
    .kpi-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #0F172A;
        margin-top: 0.25rem;
    }

    /* Optimized Route Presentation Area */
    .route-badge-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        align-items: center;
        background-color: #F1F5F9;
        padding: 1rem;
        border-radius: 8px;
        border: 1px dashed #CBD5E1;
        margin-top: 0.5rem;
    }
    .route-node-badge {
        background-color: #2563EB;
        color: #FFFFFF;
        padding: 0.35rem 0.75rem;
        border-radius: 6px;
        font-family: monospace;
        font-weight: 600;
        font-size: 0.95rem;
    }
    .route-arrow {
        color: #64748B;
        font-weight: 700;
        font-size: 0.9rem;
    }

    /* Custom Steps Logs */
    .step-timeline-item {
        border-left: 2px solid #E2E8F0;
        padding-left: 1.25rem;
        position: relative;
        margin-bottom: 1.25rem;
    }
    .step-timeline-item::before {
        content: '';
        position: absolute;
        left: -5px;
        top: 4px;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #3B82F6;
    }
    .step-title {
        font-size: 0.95rem;
        font-weight: 600;
        color: #1E293B;
    }
    .step-details {
        font-size: 0.85rem;
        color: #64748B;
        margin-top: 0.15rem;
    }

    /* FIX: Force Sidebar Native Text Elements to Render Clear Crisp White */
    [data-testid="stSidebar"] {
        background-color: #0F172A !important;
        border-right: 1px solid #1E293B;
    }
    [data-testid="stSidebar"] p, 
    [data-testid="stSidebar"] span, 
    [data-testid="stSidebar"] label {
        color: #F1F5F9 !important;
        font-weight: 500;
    }
    .sidebar-brand-block {
        padding: 1rem 0rem 1rem 0rem;
        border-bottom: 1px solid #1E293B;
        margin-bottom: 1.5rem;
    }
    .sidebar-title {
        color: #FFFFFF !important;
        font-size: 1.3rem;
        font-weight: 700;
    }
    .sidebar-subtitle {
        color: #94A3B8 !important;
        font-size: 0.8rem;
        margin-top: 0.25rem;
    }

    /* FIX: Modern Styled Container Block for Segment Filters / Radio Boxes */
    .strategy-card-wrapper {
        background-color: #1E293B;
        border: 1px solid #334155;
        border-radius: 8px;
        padding: 1rem;
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* Remove the raw empty block gaps generated under tabs layout structures */
    div[data-testid="stVerticalBlock"] > div[style*="background-color: white"] {
        display: none !important;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_resource
def initialize_city_network():
    """
    Constructs a realistic urban transit network layout model.
    """
    city_graph = Graph()
    
    # Register core city sectors
    sectors = {
        'H1': 'Central Hub (H1)', 'S1': 'North Sector (S1)', 
        'S2': 'East Industrial (S2)', 'S3': 'South Residential (S3)',
        'S4': 'West Tech Park (S4)', 'A1': 'Airport Logistics (A1)',
        'H2': 'Secondary Hub (H2)'
    }
    for sector_id, label in sectors.items():
        city_graph.add_node(sector_id, label)

    # Establish routing edges: (source, destination, distance_km, speed_limit_kmh)
    edges = [
        ('H1', 'S1', 8.5, 45.0),  ('H1', 'S2', 12.0, 50.0), ('H1', 'S4', 6.2, 40.0),
        ('S1', 'A1', 15.4, 80.0), ('S2', 'A1', 10.1, 70.0), ('S4', 'S3', 9.0, 45.0),
        ('S3', 'H2', 5.5, 40.0),  ('A1', 'H2', 18.0, 90.0), ('S2', 'S3', 7.8, 50.0),
        ('S1', 'S2', 4.1, 35.0)
    ]
    for edge in edges:
        city_graph.add_edge(edge[0], edge[1], edge[2], edge[3])
        city_graph.add_edge(edge[1], edge[0], edge[2], edge[3])
        
    return city_graph

# Instantiate global city network
network = initialize_city_network()

# Render Top Premium Navbar Design in its dedicated container box
st.markdown("""
    <div class="enterprise-navbar">
        <div class="navbar-title">Intelligent Route Planner Network Optimization Dashboard</div>
        <div class="navbar-subtitle">Enterprise-level operations view for tracking network routes, processing graph runtimes, and verifying infrastructural analytics.</div>
    </div>
""", unsafe_allow_html=True)

# Sidebar UI Construction & Styling Injection
with st.sidebar:
    st.markdown("""
        <div class="sidebar-brand-block">
            <div class="sidebar-title">Control Panel</div>
            <div class="sidebar-subtitle">Graph Engine Parameter Selection</div>
        </div>
    """, unsafe_allow_html=True)
    
    all_nodes = network.get_all_nodes()
    
    start_node = st.selectbox("Select Start Location (Source)", all_nodes, index=0)
    target_node = st.selectbox("Select Target Location (Destination)", all_nodes, index=5)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Styled block container for strategy priority choices
    st.markdown("Optimization Priority Strategy", unsafe_allow_html=True)
    st.markdown('<div class="strategy-card-wrapper">', unsafe_allow_html=True)
    optimization_strategy = st.radio(
        label="Select Weight Type:",
        options=('Distance (Kilometers)', 'Time (Minutes)'),
        label_visibility="collapsed"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    metric_key = 'distance' if 'Distance' in optimization_strategy else 'time'
    
    st.markdown("<br><hr style='border-color: #1E293B;'><br>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-brand-block' style='padding:0; margin-bottom:1rem;'><div class='sidebar-title' style='font-size:1rem;'>Diagnostics</div></div>", unsafe_allow_html=True)
    diagnostic_node = st.selectbox("Select Node for Traversal Diagnostics", all_nodes, index=0)

# Execute Core Dijkstra Routing Engine Logic
optimized_path, total_computed_cost = dijkstra(network, start_node, target_node, metric_key)

# Main Workspace Structural Layout Tabs
view_tabs = st.tabs(["Path Analysis Metrics", "Interactive Graph Visualization Mapping", "Network Discovery Logs"])

# ==========================================
# TAB 1: PATH ANALYSIS METRICS
# ==========================================
with view_tabs[0]:
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-header">Optimized Route Analytics Summary</div>', unsafe_allow_html=True)
    
    if not optimized_path or total_computed_cost == float('inf'):
        st.error("No viable path matches your structural configurations.")
    else:
        total_dist_km = 0.0
        total_time_min = 0.0
        for i in range(len(optimized_path) - 1):
            edge_info = network.get_neighbors(optimized_path[i])[optimized_path[i+1]]
            total_dist_km += edge_info['distance']
            total_time_min += edge_info['time']

        kpi_col1, kpi_col2 = st.columns(2)
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container">
                    <div class="kpi-label">Calculated Net Distance</div>
                    <div class="kpi-value">{round(total_dist_km, 2)} KM</div>
                </div>
            """, unsafe_allow_html=True)
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container time-variant">
                    <div class="kpi-label">Calculated Cumulative Time</div>
                    <div class="kpi-value">{round(total_time_min, 2)} Mins</div>
                </div>
            """, unsafe_allow_html=True)

        st.markdown("<br><strong>Optimal Route Sequence Node Sequence:</strong>", unsafe_allow_html=True)
        
        badge_html = '<div class="route-badge-container">'
        for idx, node in enumerate(optimized_path):
            badge_html += f'<span class="route-node-badge">{node}</span>'
            if idx < len(optimized_path) - 1:
                badge_html += '<span class="route-arrow"> &rarr; </span>'
        badge_html += '</div>'
        st.markdown(badge_html, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="card-header" style="font-size:1.05rem; padding-bottom:0.5rem; margin-bottom:1rem;">Segment Progression Log</div>', unsafe_allow_html=True)
        
        for i in range(len(optimized_path) - 1):
            u, v = optimized_path[i], optimized_path[i+1]
            edge_data = network.get_neighbors(u)[v]
            st.markdown(f"""
                <div class="step-timeline-item">
                    <div class="step-title">Leg {i+1} : Transit from Node {u} to Node {v}</div>
                    <div class="step-details">
                        Segment Distance: {edge_data['distance']} KM | 
                        Designated Speed Limit: {edge_data['speed_limit']} KM/H | 
                        Calculated Traversal Duration: {edge_data['time']} Minutes
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
    st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# TAB 2: INTERACTIVE GRAPH VISUALIZATION MAPPING
# ==========================================
with view_tabs[1]:
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-header">Geographic Graph Projection Canvas</div>', unsafe_allow_html=True)
    
    dot = graphviz.Digraph(comment='Urban Transit Map')
    dot.attr(rankdir='LR', size='10,6', bgcolor='transparent')
    
    active_path_edges = set()
    if optimized_path:
        for i in range(len(optimized_path) - 1):
            active_path_edges.add((optimized_path[i], optimized_path[i+1]))

    for node in network.get_all_nodes():
        if optimized_path and node in optimized_path:
            if node == start_node:
                dot.node(node, label=node, color='#10B981', style='filled', fillcolor='#D1FAE5', shape='doublecircle', penwidth='3.0', fontname='Helvetica', fontcolor='#065F46')
            elif node == target_node:
                dot.node(node, label=node, color='#EF4444', style='filled', fillcolor='#FEE2E2', shape='doublecircle', penwidth='3.0', fontname='Helvetica', fontcolor='#991B1B')
            else:
                dot.node(node, label=node, color='#3B82F6', style='filled', fillcolor='#DBEAFE', penwidth='2.0', fontname='Helvetica', fontcolor='#1E40AF')
        else:
            dot.node(node, label=node, color='#9CA3AF', style='filled', fillcolor='#F8FAFC', fontname='Helvetica', fontcolor='#475569')

    for source_node in network.get_all_nodes():
        for dest_node, metrics in network.get_neighbors(source_node).items():
            edge_pair = (source_node, dest_node)
            label_text = f"  {metrics['distance']}km, {metrics['time']}m  "
            
            if edge_pair in active_path_edges:
                dot.edge(source_node, dest_node, label=label_text, color='#10B981', penwidth='3.5', fontcolor='#047857', fontname='Helvetica-Bold')
            else:
                dot.edge(source_node, dest_node, label=label_text, color='#E2E8F0', style='dashed', fontcolor='#94A3B8', fontname='Helvetica', penwidth='1.5')

    st.graphviz_chart(dot, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# TAB 3: NETWORK DISCOVERY LOGS
# ==========================================
with view_tabs[2]:
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-header">Algorithmic Structural Traversal Performance Diagnostic</div>', unsafe_allow_html=True)
    
    st.markdown(f"The sequences below represent structural scans executing from the node reference: **{diagnostic_node}**.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    log_col1, log_col2 = st.columns(2)
    with log_col1:
        st.markdown("<strong>Breadth-First Search (BFS) Order</strong>", unsafe_allow_html=True)
        st.info(" -> ".join(run_bfs(network, diagnostic_node)))
        
    with log_col2:
        st.markdown("<strong>Depth-First Search (DFS) Order</strong>", unsafe_allow_html=True)
        st.warning(" -> ".join(run_dfs(network, diagnostic_node)))
        
    st.markdown('</div>', unsafe_allow_html=True)