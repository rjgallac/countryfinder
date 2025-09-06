import plotly.express as px

country = input("Enter the name of a country: ")
data = {
    'Country': [country],
    'Values': [100]
}
fig = px.choropleth(
    data,
    locations='Country',
    locationmode='country names',

    color='Values',
    color_continuous_scale=px.colors.sequential.Plasma,
    title=f'Choropleth Map for {country}'
)
fig.show()