import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_prisma_taxonomy():
    fig, ax = plt.subplots(figsize=(15, 10))
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Style definitions
    font_main = {'fontsize': 10, 'fontweight': 'bold'}
    font_list = {'fontsize': 9, 'family': 'sans-serif'}

    def draw_box(x, y, text, w=2.8, h=0.8, color='white', ec='black'):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", ec=ec, fc=color, lw=2)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', **font_main, wrap=True)

    # --- LEVEL 1: Root Node ---
    draw_box(0.5, 4.5, "PRISMA Research\nMethodology", color='#e3f2fd', ec='#1565c0')

    # --- LEVEL 2: Main Stages ---
    draw_box(4, 7.5, "Identification Phase", color='#fff3e0', ec='#e65100')
    draw_box(4, 4.5, "Screening & Eligibility", color='#fce4ec', ec='#c2185b')
    draw_box(4, 1.5, "Final Selection", color='#f1f8e9', ec='#33691e')

    # --- LEVEL 3: Detailed Branches (Matching your Image Style) ---
    # Identification Details
    draw_box(8, 8.2, "Initial Records (n=285)\nIEEE, Springer, MDPI", color='#fff9c4', ec='#fbc02d')
    draw_box(8, 6.8, "Duplicates Removed\n(n=95)", color='#fff9c4', ec='#fbc02d')

    # Screening Details
    draw_box(8, 5.2, "Title/Abstract Screening\n(n=190)", color='#f8bbd0', ec='#ad1457')
    draw_box(8, 3.8, "Full-Text Eligibility\n(n=65)", color='#f8bbd0', ec='#ad1457')

    # Final Inclusion Detail
    draw_box(8, 1.5, "Included Studies\n(n=50)", color='#dcedc8', ec='#558b2f')

    # --- LEVEL 4: Data Distribution (The Category List) ---
    list_text = (
        "1. Authenticity (n=15)\n"
        "2. Confidentiality (n=15)\n"
        "3. Integrity (n=10)\n"
        "4. Non-Cryptographic (n=10)"
    )
    
    # List Container
    rect_list = patches.FancyBboxPatch((11.5, 0.8), 3.2, 2.2, boxstyle="round,pad=0.1", ec='#33691e', fc='#f1f8e9', lw=1)
    ax.add_patch(rect_list)
    ax.text(11.6, 1.9, list_text, va='center', ha='left', **font_list)

    # --- CONNECTORS (Logic matching your image) ---
    def connect(x1, y1, x2, y2):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", connectionstyle="angle,angleA=0,angleB=90,rad=10", lw=1.2, color='#455a64'))

    # Root to Stages
    connect(3.3, 4.9, 4, 7.9)
    connect(3.3, 4.9, 4, 4.9)
    connect(3.3, 4.9, 4, 1.9)

    # Stages to Branches
    connect(6.8, 7.9, 8, 8.6)
    connect(6.8, 7.9, 8, 7.2)
    
    connect(6.8, 4.9, 8, 5.6)
    connect(6.8, 4.9, 8, 4.2)
    
    connect(6.8, 1.9, 8, 1.9)
    
    # Branch to Final List
    ax.annotate('', xy=(11.5, 1.9), xytext=(10.8, 1.9), arrowprops=dict(arrowstyle="->", lw=1.2, color='#455a64'))

    plt.savefig('prisma_taxonomy_style.png', dpi=300, bbox_inches='tight')
    print("Success! The image 'prisma_taxonomy_style.png' has been created.")
    plt.show()

if __name__ == "__main__":
    draw_prisma_taxonomy()