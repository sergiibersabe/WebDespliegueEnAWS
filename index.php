<?php

require_once 'db_config.php';


$conn = new mysqli(DB_HOST, DB_USER, DB_PASS, DB_NAME);

// Verificar conexión
if ($conn->connect_error) {
    error_log("Error de conexión: " . $conn->connect_error); 
    die("<h1>Error de servicio</h1><p>No se puede conectar a la base de datos en este momento.</p>");
}


$sql = "SELECT * FROM partidos ORDER BY fecha DESC";
$result = $conn->query($sql);
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Liga AWS en Directo</title>
    <style>
        body { font-family: 'Segoe UI', sans-serif; text-align: center; background-color: #f4f4f4; padding: 20px; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 15px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); }
        h1 { color: #232f3e; }
        .estadio { width: 100%; max-height: 300px; object-fit: cover; border-radius: 10px; margin-bottom: 20px; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th { background-color: #ff9900; color: white; padding: 15px; }
        td { padding: 12px; border-bottom: 1px solid #ddd; }
        tr:hover { background-color: #f1f1f1; }
        .goles { font-size: 1.2em; font-weight: bold; color: #d13212; }
    </style>
</head>
<body>
    <div class="container">
        <h1>⚽ Resultados en Directo</h1>
        
        <img src="<?php echo S3_IMAGE_URL; ?>" alt="Estadio" class="estadio">
        
        <table>
            <tr>
                <th>Local</th>
                <th>Res.</th>
                <th>Visitante</th>
                <th>Fecha</th>
            </tr>
            <?php
            if ($result && $result->num_rows > 0) {
                while($row = $result->fetch_assoc()) {
                    echo "<tr>";
                    echo "<td>" . htmlspecialchars($row["equipo_local"]) . "</td>";
                    echo "<td class='goles'>" . htmlspecialchars($row["goles_local"]) . " - " . htmlspecialchars($row["goles_visitante"]) . "</td>";
                    echo "<td>" . htmlspecialchars($row["equipo_visitante"]) . "</td>";
                    echo "<td>" . htmlspecialchars($row["fecha"]) . "</td>";
                    echo "</tr>";
                }
            } else {
                echo "<tr><td colspan='4'>No hay partidos registrados o error en la consulta.</td></tr>";
            }
            $conn->close();
            ?>
        </table>
    </div>
</body>
</html>