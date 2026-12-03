<?php
/**
 * Template Name: Porównywarka Modeli (Gamefields)
 * Template Post Type: page
 *
 * Szablon decyzyjny i porównywarka 8 modeli aren Gamefields z generatorem 1-stronicowej Karty dla Decydenta A4.
 * Lokalizacja w motywie: gamefields/templates/page-porownywarka.php
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

get_header();

$shop_json_path = get_template_directory() . '/data/studio-shop.json';
$raw_shop_data  = array();
if ( file_exists( $shop_json_path ) ) {
	$decoded = json_decode( file_get_contents( $shop_json_path ), true );
	if ( is_array( $decoded ) ) {
		$raw_shop_data = $decoded;
	}
}

$comp_models = array(
	array(
		'id'          => 'panna-ring',
		'code'        => 'GF-CT-001',
		'name'        => 'Panna Ring',
		'shape'       => 'Okrąg Ø ~5,0 m',
		'height'      => '1,00 m',
		'players'     => '1 na 1 (panna / technika)',
		'min_plot'    => '7,0 × 7,0 m',
		'base_net'    => 40000,
		'surface_net' => 47800,
		'pattern_net' => 49400,
		'street_safe' => 'Średnia (banda 1,0 m)',
		'kids_view'   => 'Bardzo dobra',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Małe skwery, patia, podwórka kamienic i przedszkola.',
		'tags'        => array( 'small-plot', 'kids' ),
	),
	array(
		'id'          => 'panna-play',
		'code'        => 'GF-CT-002',
		'name'        => 'Panna Play',
		'shape'       => 'Okrąg Ø ~6,0 m',
		'height'      => '0,90 m – 1,52 m (łuki)',
		'players'     => '1 na 1 / szybkie turnieje',
		'min_plot'    => '8,0 × 8,0 m',
		'base_net'    => 40000,
		'surface_net' => 51000,
		'pattern_net' => 53200,
		'street_safe' => 'Wysoka (łuki nad bramkami)',
		'kids_view'   => 'Bardzo dobra',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Najpopularniejszy wybór dla szkół, parków i Budżetu Obywatelskiego.',
		'tags'        => array( 'budget', 'kids' ),
	),
	array(
		'id'          => 'panna-cage-90',
		'code'        => 'GF-CT-005',
		'name'        => 'Panna Octa Cage 90',
		'shape'       => 'Ośmiokąt / Ø ~6,0 m',
		'height'      => '0,90 m',
		'players'     => '1 na 1 (dzieci 6–12 lat)',
		'min_plot'    => '8,0 × 8,0 m',
		'base_net'    => 36000,
		'surface_net' => 47400,
		'pattern_net' => 49600,
		'street_safe' => 'Podstawowa (niska banda)',
		'kids_view'   => 'Pełna widoczność 360°',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Najniższy próg wejścia cenowego oraz pełna kontrola wzrokowa opiekunów.',
		'tags'        => array( 'budget', 'kids' ),
	),
	array(
		'id'          => 'panna-cage-180',
		'code'        => 'GF-CT-006',
		'name'        => 'Panna Octa Cage 180',
		'shape'       => 'Ośmiokąt / Ø ~6,0 m',
		'height'      => '1,80 m',
		'players'     => '1 na 1 / 2 na 2 (intensywna gra)',
		'min_plot'    => '8,0 × 8,0 m',
		'base_net'    => 58000,
		'surface_net' => 69400,
		'pattern_net' => 71600,
		'street_safe' => 'Wyższa banda — dobór zabezpieczeń do miejsca',
		'kids_view'   => 'Ażurowa góra',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Lokalizacje przy ruchliwej ulicy, parkingu lub oknach osiedla.',
		'tags'        => array( 'street', 'multi' ),
	),
	array(
		'id'          => 'panna-octa',
		'code'        => 'GF-CT-008',
		'name'        => 'Panna Octa',
		'shape'       => 'Ośmiokąt 4,96 m',
		'height'      => '1,22 m',
		'players'     => '1 na 1',
		'min_plot'    => '7,0 × 7,0 m',
		'base_net'    => 49000,
		'surface_net' => 60900,
		'pattern_net' => 63300,
		'street_safe' => 'Wysoka (banda 1,22 m)',
		'kids_view'   => 'Dobra',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Place miejskie, skwery i zamówienia gminne o geometrycznej architekturze.',
		'tags'        => array( 'small-plot', 'street' ),
	),
	array(
		'id'          => 'panna-grid',
		'code'        => 'GF-CT-007',
		'name'        => 'Panna Grid',
		'shape'       => 'Prostokąt 6,21 × 4,65 m',
		'height'      => '1,10 m',
		'players'     => '1 na 1 / 2 na 2',
		'min_plot'    => '8,5 × 6,8 m',
		'base_net'    => 51000,
		'surface_net' => 66500,
		'pattern_net' => 69500,
		'street_safe' => 'Wysoka',
		'kids_view'   => 'Dobra',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Wpisanie się w istniejące prostokątne place asfaltowe lub zatoki przy szkołach.',
		'tags'        => array( 'multi' ),
	),
	array(
		'id'          => 'panna-court',
		'code'        => 'GF-CT-003',
		'name'        => 'Panna Court',
		'shape'       => 'Prostokąt 7,14 × 5,57 m',
		'height'      => '0,90 m – 1,22 m',
		'players'     => '1 na 1 / 2 na 2',
		'min_plot'    => '9,2 × 7,6 m',
		'base_net'    => 69000,
		'surface_net' => 84700,
		'pattern_net' => 87800,
		'street_safe' => 'Wysoka',
		'kids_view'   => 'Bardzo dobra',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Większa przestrzeń do gry 2v2 dla starszej młodzieży i akademii piłkarskich.',
		'tags'        => array( 'multi' ),
	),
	array(
		'id'          => 'street-arena-15',
		'code'        => 'GF-CT-004',
		'name'        => 'Street Arena 15',
		'shape'       => 'Pełne 15,0 × 10,0 m',
		'height'      => '1,10 m / 2,00 m za bramkami',
		'players'     => '3 na 3 / 4 na 4 (Street Football)',
		'min_plot'    => '17,0 × 12,0 m',
		'base_net'    => 100000,
		'surface_net' => 159300,
		'pattern_net' => 171200,
		'street_safe' => 'Maksymalna (2 m za bramkami)',
		'kids_view'   => 'Bardzo dobra',
		'wheelchair'  => 'Do indywidualnego sprawdzenia',
		'best_for'    => 'Duże projekty dzielnicowe, Orliki i kompleksy deweloperskie.',
		'tags'        => array( 'multi', 'street' ),
	),
);

$json_comp = wp_json_encode( $comp_models, JSON_UNESCAPED_UNICODE );
?>

<style>
.gf-cmp-page {
	background: #F7F7F5;
	color: #141413;
	font-family: 'GHInter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
	padding-bottom: 96px;
}
.gf-cmp-container {
	max-width: 1280px;
	margin: 0 auto;
	padding: 0 24px;
}
.gf-cmp-eyebrow {
	display: inline-flex;
	align-items: center;
	gap: 8px;
	font-size: 12px;
	font-weight: 600;
	letter-spacing: 0.06em;
	text-transform: uppercase;
	color: #6B6B66;
	margin-bottom: 14px;
}
.gf-cmp-dot {
	width: 7px;
	height: 7px;
	border-radius: 50%;
	background: #E53935;
}
.gf-cmp-hero {
	padding: 56px 0 36px;
	border-bottom: 1px solid #E2E2DE;
}
.gf-cmp-title {
	font-size: clamp(32px, 4.4vw, 54px);
	line-height: 1.06;
	font-weight: 600;
	letter-spacing: -0.03em;
	margin: 0 0 16px;
}
.gf-cmp-lead {
	font-size: 17px;
	line-height: 1.55;
	color: #4A4A46;
	max-width: 720px;
	margin: 0;
}

/* Filtry scenariuszy + przełącznik VAT */
.gf-cmp-toolbar {
	display: flex;
	justify-content: space-between;
	align-items: center;
	flex-wrap: wrap;
	gap: 14px;
	margin: 28px 0 24px;
}
.gf-cmp-filters {
	display: flex;
	flex-wrap: wrap;
	gap: 8px;
}
.gf-cmp-pill {
	background: #FFFFFF;
	border: 1px solid #D8D8D2;
	border-radius: 999px;
	padding: 9px 16px;
	font-size: 13px;
	font-weight: 500;
	color: #141413;
	cursor: pointer;
	transition: all 0.15s ease;
}
.gf-cmp-pill.is-active {
	background: #141413;
	color: #FFFFFF;
	border-color: #141413;
}
.gf-cmp-vat {
	display: inline-flex;
	background: #E8E8E3;
	border-radius: 999px;
	padding: 3px;
}
.gf-cmp-vat-btn {
	border: none;
	background: transparent;
	padding: 7px 14px;
	border-radius: 999px;
	font-size: 12.5px;
	font-weight: 600;
	color: #5A5A55;
	cursor: pointer;
}
.gf-cmp-vat-btn.is-active {
	background: #FFFFFF;
	color: #141413;
}

/* Tabela porównawcza */
.gf-cmp-table-wrap {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 16px;
	overflow-x: auto;
}
.gf-cmp-table {
	width: 100%;
	border-collapse: collapse;
	min-width: 980px;
	font-size: 13.5px;
}
.gf-cmp-table th,
.gf-cmp-table td {
	padding: 15px 16px;
	text-align: left;
	border-bottom: 1px solid #ECECE8;
	vertical-align: top;
}
.gf-cmp-table th {
	background: #FAFAF8;
	font-size: 12px;
	font-weight: 600;
	text-transform: uppercase;
	letter-spacing: 0.04em;
	color: #6B6B66;
}
.gf-cmp-table tr.is-dimmed {
	opacity: 0.35;
}
.gf-cmp-table tr.is-highlighted {
	background: #FFFDFC;
}
.gf-cmp-model-name {
	font-size: 15.5px;
	font-weight: 600;
	color: #141413;
	display: block;
}
.gf-cmp-model-code {
	font-size: 11.5px;
	color: #6B6B66;
	font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
}
.gf-cmp-price {
	font-weight: 600;
	font-size: 15px;
	color: #141413;
	white-space: nowrap;
}
.gf-cmp-btn-a4 {
	background: #141413;
	color: #FFFFFF;
	border: none;
	border-radius: 999px;
	padding: 8px 14px;
	font-size: 12px;
	font-weight: 600;
	cursor: pointer;
	white-space: nowrap;
}
.gf-cmp-btn-a4:hover {
	background: #E53935;
}

/* Modal / Karta dla Decydenta A4 */
.gf-cmp-a4-box {
	margin-top: 40px;
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 16px;
	padding: 28px;
}
.gf-cmp-a4-sheet {
	background: #FAFAF8;
	border: 1px solid #DCDCD6;
	border-radius: 12px;
	padding: 28px;
	margin-top: 18px;
}
.gf-cmp-a4-grid {
	display: grid;
	grid-template-columns: repeat(4, 1fr);
	gap: 14px;
	margin: 18px 0;
}
.gf-cmp-a4-stat {
	background: #FFFFFF;
	border: 1px solid #E6E6E1;
	border-radius: 10px;
	padding: 14px;
}
.gf-cmp-a4-stat span {
	display: block;
	font-size: 11.5px;
	color: #6B6B66;
	margin-bottom: 4px;
}
.gf-cmp-a4-stat strong {
	font-size: 15px;
	color: #141413;
}
@media (max-width: 768px) {
	.gf-cmp-a4-grid {
		grid-template-columns: 1fr 1fr;
	}
}
@media print {
	header, footer, .gf-cmp-hero, .gf-cmp-toolbar, .gf-cmp-table-wrap, .gf-cmp-no-print {
		display: none !important;
	}
	.gf-cmp-a4-box {
		border: none !important;
		padding: 0 !important;
		margin: 0 !important;
	}
}
</style>

<main id="primary" class="gf-cmp-page">
	<div class="gf-cmp-container">
		<section class="gf-cmp-hero">
			<div class="gf-cmp-eyebrow">
				<span class="gf-cmp-dot"></span>
				Porównywarka techniczna · 8 modeli Gamefields
			</div>
			<h1 class="gf-cmp-title">Którą arenę wybrać? Porównanie modeli i wymiarów.</h1>
			<p class="gf-cmp-lead">
				Zestawienie wszystkich 8 systemów pod kątem wysokości band, bezpieczeństwa przy ulicy, widoczności dla opiekunów oraz budżetu. Kliknij dowolny model, aby wygenerować 1-stronicową Kartę dla Decydenta (dyrektora szkoły, burmistrza lub zarządu).
			</p>
		</section>

		<div class="gf-cmp-toolbar">
			<div class="gf-cmp-filters" id="cmp-filters">
				<button type="button" class="gf-cmp-pill is-active" data-filter="all">Wszystkie modele (8)</button>
				<button type="button" class="gf-cmp-pill" data-filter="street">Przy ulicy / parkingu (wysokie bandy)</button>
				<button type="button" class="gf-cmp-pill" data-filter="kids">Dla młodszych dzieci (widoczność)</button>
				<button type="button" class="gf-cmp-pill" data-filter="budget">Najniższy budżet (od 36 tys. zł)</button>
				<button type="button" class="gf-cmp-pill" data-filter="small-plot">Mały plac (do 7 × 7 m)</button>
				<button type="button" class="gf-cmp-pill" data-filter="multi">Gra 2v2 / 3v3</button>
			</div>

			<div class="gf-cmp-vat">
				<button type="button" class="gf-cmp-vat-btn is-active" data-vat="net">Ceny Netto</button>
				<button type="button" class="gf-cmp-vat-btn" data-vat="gross">Brutto (23% VAT)</button>
			</div>
		</div>

		<div class="gf-cmp-table-wrap">
			<table class="gf-cmp-table">
				<thead>
					<tr>
						<th>Model</th>
						<th>Wymiary i wysokość</th>
						<th>Min. plac</th>
						<th>Bezpieczeństwo przy ulicy</th>
						<th>Sama konstrukcja</th>
						<th>Z nawierzchnią i wzorem</th>
						<th>Dla kogo</th>
						<th>Karta A4</th>
					</tr>
				</thead>
				<tbody id="cmp-tbody"></tbody>
			</table>
		</div>

		<!-- KARTA DLA DECYDENTA A4 -->
		<section class="gf-cmp-a4-box" id="karta-decydenta">
			<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
				<div>
					<div class="gf-cmp-eyebrow" style="margin-bottom:4px;">
						<span class="gf-cmp-dot"></span>
						1-stronicowe podsumowanie dla Dyrektora / Burmistrza / Zarządu
					</div>
					<h2 style="font-size:22px; margin:0;" id="a4-heading">Karta decyzyjna: Panna Play (GF-CT-002)</h2>
				</div>
				<button type="button" class="gf-cmp-btn-a4 gf-cmp-no-print" style="padding:11px 20px; font-size:13.5px;" onclick="window.print()">
					Drukuj / Zapisz kartę jako PDF
				</button>
			</div>

			<div class="gf-cmp-a4-sheet">
				<p style="margin:0 0 12px; font-size:14.5px; line-height:1.55;" id="a4-desc"></p>
				<div class="gf-cmp-a4-grid">
					<div class="gf-cmp-a4-stat">
						<span>Wymiary zewnętrzne</span>
						<strong id="a4-shape"></strong>
					</div>
					<div class="gf-cmp-a4-stat">
						<span>Minimalny teren</span>
						<strong id="a4-plot"></strong>
					</div>
					<div class="gf-cmp-a4-stat">
						<span>Konstrukcja z bramkami</span>
						<strong id="a4-base"></strong>
					</div>
					<div class="gf-cmp-a4-stat">
						<span>Komplet z płytą i wzorem</span>
						<strong id="a4-pattern"></strong>
					</div>
				</div>
				<p style="margin:0; font-size:13px; color:#4A4A46; line-height:1.55;">
					<strong>Kluczowe argumenty inwestycyjne:</strong>
					1) Utrzymanie i przeglądy zgodnie z zaleceniami producenta (pełne wypełnienie stalowe bramek).
					2) Bezpieczeństwo otoczenia — bandy ograniczają wypadanie piłki.
					3) Wysoka przepustowość — dynamiczne mecze 1 na 1 (2–3 min) pozwalają zagrać ponad 20 osobom w ciągu jednej godziny lekcyjnej.
					4) Formalności inwestycji należy sprawdzić w urzędzie.
				</p>
			</div>
		</section>
	</div>
</main>

<script>
(function() {
	const models = <?php echo $json_comp; ?>;
	let activeFilter = 'all';
	let vatMode = 'net';
	let selectedModel = models[1]; // Panna Play domyślnie

	const fmt = (n) => Math.round(n * (vatMode === 'gross' ? 1.23 : 1)).toLocaleString('pl-PL') + ' zł';

	function renderTable() {
		const tbody = document.getElementById('cmp-tbody');
		tbody.innerHTML = '';

		models.forEach(m => {
			const matches = activeFilter === 'all' || (m.tags && m.tags.includes(activeFilter));
			const tr = document.createElement('tr');
			if (!matches) tr.classList.add('is-dimmed');
			if (selectedModel && selectedModel.id === m.id) tr.classList.add('is-highlighted');

			tr.innerHTML = `
				<td>
					<span class="gf-cmp-model-name">${m.name}</span>
					<span class="gf-cmp-model-code">${m.code}</span>
				</td>
				<td><strong>${m.shape}</strong><br><span style="color:#6B6B66; font-size:12.5px;">Banda: ${m.height}</span></td>
				<td><strong>${m.min_plot}</strong></td>
				<td>${m.street_safe}</td>
				<td class="gf-cmp-price">od ${fmt(m.base_net)}</td>
				<td class="gf-cmp-price" style="color:#E53935;">od ${fmt(m.pattern_net)}</td>
				<td style="max-width:240px; color:#4A4A46;">${m.best_for}</td>
				<td><button type="button" class="gf-cmp-btn-a4" data-id="${m.id}">Wybierz kartę</button></td>
			`;
			tbody.appendChild(tr);
		});

		tbody.querySelectorAll('.gf-cmp-btn-a4').forEach(btn => {
			btn.addEventListener('click', function() {
				const found = models.find(x => x.id === this.dataset.id);
				if (found) {
					selectedModel = found;
					renderTable();
					renderA4();
					document.getElementById('karta-decydenta').scrollIntoView({ behavior: 'smooth' });
				}
			});
		});
	}

	function renderA4() {
		const m = selectedModel;
		const suffix = vatMode === 'gross' ? ' brutto' : ' netto';
		document.getElementById('a4-heading').textContent = 'Karta decyzyjna: ' + m.name + ' (' + m.code + ')';
		document.getElementById('a4-desc').textContent =
			'Rekomendowany model: ' + m.name + ' — ' + m.best_for + ' Format gry: ' + m.players + '.';
		document.getElementById('a4-shape').textContent = m.shape + ' (H: ' + m.height + ')';
		document.getElementById('a4-plot').textContent = m.min_plot;
		document.getElementById('a4-base').textContent = 'od ' + fmt(m.base_net) + suffix;
		document.getElementById('a4-pattern').textContent = 'od ' + fmt(m.pattern_net) + suffix;
	}

	document.querySelectorAll('#cmp-filters .gf-cmp-pill').forEach(btn => {
		btn.addEventListener('click', function() {
			document.querySelectorAll('#cmp-filters .gf-cmp-pill').forEach(b => b.classList.remove('is-active'));
			this.classList.add('is-active');
			activeFilter = this.dataset.filter;
			renderTable();
		});
	});

	document.querySelectorAll('.gf-cmp-vat-btn').forEach(btn => {
		btn.addEventListener('click', function() {
			document.querySelectorAll('.gf-cmp-vat-btn').forEach(b => b.classList.remove('is-active'));
			this.classList.add('is-active');
			vatMode = this.dataset.vat;
			renderTable();
			renderA4();
		});
	});

	renderTable();
	renderA4();
})();
</script>

<?php
get_footer();
