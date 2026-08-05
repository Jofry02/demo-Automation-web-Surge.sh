# Etapa 1: Construccion (Build)
# Utilizamos el SDK completo de .NET para compilar el codigo
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY . .
# Publicamos la aplicacion en la carpeta /app/publish
RUN dotnet publish "HolaMundoWeb.csproj" -c Release -o /app/publish

# Etapa 2: Ejecucion (Runtime)
# Utilizamos una imagen mucho mas ligera solo para correr la app, sin el SDK
FROM mcr.microsoft.com/dotnet/aspnet:8.0
WORKDIR /app
COPY --from=build /app/publish .

# Le indicamos a Docker como encender la app
ENTRYPOINT ["dotnet", "HolaMundoWeb.dll"]