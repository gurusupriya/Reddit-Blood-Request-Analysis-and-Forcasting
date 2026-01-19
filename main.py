from processed import processing
from visualization import plot_trends

df=processing()
plot_trends(df, selected_region="Delhi")