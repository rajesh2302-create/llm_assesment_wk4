import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# --- 1. Single-Head Self-Attention ---
def softmax(x):
    exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
    return exp_x / np.sum(exp_x, axis=-1, keepdims=True)

def single_head_attention(X, W_q, W_k, W_v):
    Q = X @ W_q
    K = X @ W_k
    V = X @ W_v
    d_k = K.shape[-1]
    
    scores = (Q @ K.T) / np.sqrt(d_k)
    weights = softmax(scores)
    output = weights @ V
    return weights, output

# Input: 4 tokens, 8 dimensions
X = np.random.randn(4, 8)
W_q, W_k, W_v = np.random.randn(8, 8), np.random.randn(8, 8), np.random.randn(8, 8)

weights, single_out = single_head_attention(X, W_q, W_k, W_v)
print("4x4 Attention Weights:\n", np.round(weights, 3))
print("Row sums (should be 1.0):", np.sum(weights, axis=-1))

# --- 2. Multi-Head Attention (2 Heads, d_head = 4) ---
W_q1, W_k1, W_v1 = np.random.randn(8, 4), np.random.randn(8, 4), np.random.randn(8, 4)
W_q2, W_k2, W_v2 = np.random.randn(8, 4), np.random.randn(8, 4), np.random.randn(8, 4)
W_o = np.random.randn(8, 8)  # Output projection

_, head1 = single_head_attention(X, W_q1, W_k1, W_v1)
_, head2 = single_head_attention(X, W_q2, W_k2, W_v2)

concat = np.concatenate([head1, head2], axis=-1)  # Shape: (4, 8)
multi_head_out = concat @ W_o
print("\nMulti-Head Output Shape:", multi_head_out.shape)

# --- 3. Sinusoidal Positional Encoding (10 positions, 8 dims) ---
positions, d_model = 10, 8
pe = np.zeros((positions, d_model))

for pos in range(positions):
    for i in range(0, d_model, 2):
        div_term = 10000 ** (i / d_model)
        pe[pos, i] = np.sin(pos / div_term)
        pe[pos, i + 1] = np.cos(pos / div_term)

plt.imshow(pe, cmap="viridis", aspect="auto")
plt.colorbar(label="Encoding Value")
plt.xlabel("Dimension (0-7)")
plt.ylabel("Position (0-9)")
plt.title("Sinusoidal Positional Encoding (10x8)")
plt.savefig("positional_encoding.png")
plt.show()