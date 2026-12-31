# Set 15 — Social Media Influencer Campaign

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib plotly kaleido
   ```
2. **Dataset**: [`datasets/Influencer_Campaign.csv`](datasets/Influencer_Campaign.csv) (6 campaign posts `P01`–`P06` across Instagram, YouTube, X, and LinkedIn).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Sorted Engagement Rate Dot Plot
- **Aim**: Calculate `engagement rate = (Likes + Comments + Shares) / (Followers_K * 1000) * 100` for each post and draw a dot plot sorted by engagement rate.
- **Code**: [`codes/Set15_Exp01_Engagement_Dot_Plot.py`](codes/Set15_Exp01_Engagement_Dot_Plot.py)
- **Run Command**: `python codes/Set15_Exp01_Engagement_Dot_Plot.py`
- **Verified Console Output**:
  ```text
  Post_ID  Platform Content_Type  Engagement_Rate_pct
      P01 Instagram         Reel                 8.14
      P02   YouTube        Video                 5.80
      P06  LinkedIn      Article                 4.73
      P03 Instagram     Carousel                 3.98
      P04         X       Thread                 3.68
      P05   YouTube        Short                 3.62
  ```
- **Output**:
  ![Engagement Rate Dot Plot](outputs/Set15_Exp01_Engagement_Dot_Plot.png)

---

### Experiment 2: 100% Stacked Bar Chart of Interaction Mix by Platform
- **Aim**: Convert `Likes`, `Comments`, and `Shares` to percentages for each `Platform` and draw a 100% stacked bar chart, comparing how audiences interact on each platform.
- **Code**: [`codes/Set15_Exp02_Platform_100pct_Stacked.py`](codes/Set15_Exp02_Platform_100pct_Stacked.py)
- **Run Command**: `python codes/Set15_Exp02_Platform_100pct_Stacked.py`
- **Verified Console Output**:
  ```text
             Likes  Comments  Shares
  Platform                          
  Instagram  91.42      3.14    5.45
  LinkedIn   84.51      6.34    9.15
  X          70.14      9.50   20.36
  YouTube    88.64      3.99    7.38
  ```
- **Platform Comparison**: `Instagram` (`91.42%`) and `YouTube` (`88.64%`) are heavily **like-driven**, whereas `X` drives the highest **share (`20.36%`) and comment (`9.50%`)** rates—showing stronger conversational amplification.
- **Output**:
  ![Platform 100% Stacked](outputs/Set15_Exp02_Platform_100pct_Stacked.png)

---

### Experiment 3: Followers (Log10) vs. Likes Bubble Chart (`plotly.express`)
- **Aim**: Create a bubble chart with `plotly.express.scatter()` of `Followers_K` (`log_x=True`) against `Likes`, with size showing `Shares` and colour showing `Platform`, and interpret whether larger audiences guarantee more likes.
- **Code**: [`codes/Set15_Exp03_Followers_Likes_Plotly_Bubble.py`](codes/Set15_Exp03_Followers_Likes_Plotly_Bubble.py)
- **Run Command**: `python codes/Set15_Exp03_Followers_Likes_Plotly_Bubble.py`
- **Interpretation**: Larger follower counts help overall reach (`YouTube 820K` gets `26.5K–42K` likes), but **do not guarantee** proportionally higher likes: on the exact same `820K` audience, `YouTube Video` (`P02`: `42,000` likes) beats `Short` (`P05`: `26,500`), and `Instagram Reel` (`P01`, `250K` followers) achieves `18,500` likes vs `Carousel` (`P03`: `9,200`)—showing **content format** matters as much as audience size.
- **Output**:
  ![Followers vs Likes Bubble](outputs/Set15_Exp03_Followers_Likes_Plotly_Bubble.png)

---

### Experiment 4: Tableau Engagement Over Time, Content Type & Dashboard
- **Aim**: Import `Influencer_Campaign.csv` into Tableau, create a line chart of engagement over `Post_Date`, a bar chart by `Content_Type`, and a `Platform` filter with a dashboard filter action, and identify the best content format.
- **Best Content Format**: **Instagram `Reel`** (`8.14%` engagement rate) delivers the highest efficiency per follower, while **YouTube `Video`** (`42,000` likes, `3,500` shares) delivers the largest absolute reach.
