import plotly.express as px
from utils import df_rec_estado, df_rec_mensal, df_rec_categoria, df_vendedores

#grafico_map_estado = px.scatter_geo(df_rec_estado, lat="lat", lon="lon", scope="south america", size="Preço", template="seaborn", hover_name="Local da compra", hover_data={"lat": False, "lon": False}, title="Receita por estado")
grafico_map_estado = px.scatter_geo(
    df_rec_estado,
    lat="lat",
    lon="lon",
    size="Preço",
    template="seaborn",
    hover_name="Local da compra",
    hover_data={"lat": False, "lon": False},
    title="Receita por estado"
)

grafico_map_estado.update_geos(
    fitbounds="locations",     # ajusta zoom ao Brasil
    visible=True,              # exibe o mapa base
    showland=True,             # exibe a terra
    landcolor="whitesmoke",    # cor da terra
    showocean=True,            # exibe o oceano
    oceancolor="lightblue",    # cor do oceano
    showcountries=True,        # exibe bordas dos países
    countrycolor="black",
    showsubunits=True,       # mostra subdivisões (como estados)
    subunitcolor="gray",       # cor das bordas
    showframe=False,           # remove moldura do mapa
    projection_type="mercator" # projeção (mercator é ideal para o Brasil)
)

grafico_rec_mensal = px.line(df_rec_mensal, x="Mes", y="Preço", markers=True, range_x=(0, df_rec_mensal.max()), color="Ano", line_dash="Ano", title="Receita Mensal")

grafico_mes_estado = px.bar(df_rec_estado.head(7), x="Local da compra", y="Preço", text_auto=True, title="Top Receita por Estados")

grafico_rec_categoria = px.bar(df_rec_categoria, x="Categoria do Produto", y="Preço", text_auto=True, title="Receita por categoria")

grafico_rec_vendedores = px.bar(
    df_vendedores[["sum"]].sort_values('sum', ascending=False).head(7),
    x="sum",
    y=df_vendedores[["sum"]].sort_values('sum', ascending=False).head(7).index,
    text_auto=True,
    title="Top 7 vendedores por receita",
    color=df_vendedores[["sum"]].sort_values('sum', ascending=False).head(7).index,
    color_discrete_sequence=["#E74C3C", "#3498DB", "#27AE60", "#F1C40F", "#FC8B0A", "#380FF1", "#E60FF1", "#0AFFA5"],
    labels={"color": "Vendedores"}
    #animation_group=df_vendedores[["sum"]].sort_values('sum', ascending=False).head(7).index,
    #animation_frame=df_vendedores[["sum"]].sort_values('sum', ascending=False).head(7).index
    )

grafico_vendas_vendedores = px.bar(
    df_vendedores[["count"]].sort_values('count', ascending=False).head(7),
    x="count",
    y=df_vendedores[["count"]].sort_values('count', ascending=False).head(7).index,
    text_auto=True,
    title="Top 7 vendedores por quantidade de vendas",
    color=df_vendedores[["count"]].sort_values('count', ascending=False).head(7).index,
    color_discrete_sequence=["#E74C3C", "#3498DB", "#27AE60", "#F1C40F", "#FC8B0A", "#380FF1", "#E60FF1", "#0AFFA5"],
    labels={"color": "Vendedores"}
    )