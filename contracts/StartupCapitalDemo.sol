// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;
// GUIDA-SVILUPPO: contratto DIMOSTRATIVO per testnet (Sepolia). NON per mainnet, NON per denaro vero.
// Le "quote demo" sono un conteggio interno senza valore: non sono azioni, non sono token negoziabili fuori da questo contratto.
// Prezzo in crediti demo con curva lineare (prezzo = base + pendenza * vendute). Il lavoro svolto lo accredita il founder.
// Non compilato ne' testato: prima di deployare, provarlo su Remix con un wallet di test.
contract StartupCapitalDemo {
    struct Startup { address founder; string nome; uint256 base; uint256 pendenza; uint256 vendute; bool attiva; }
    Startup[] public startups;
    mapping(address => uint256) public crediti;                       // crediti demo, senza valore
    mapping(uint256 => mapping(address => uint256)) public quote;     // quote demo per startup e per utente
    event Registro(uint256 indexed startupId, address indexed utente, string azione, uint256 quantita, uint256 prezzo);

    function reclama() external { require(crediti[msg.sender] == 0, "gia reclamati"); crediti[msg.sender] = 1000; }
    function creaStartup(string calldata nome, uint256 base, uint256 pendenza) external returns (uint256 id) {
        startups.push(Startup(msg.sender, nome, base, pendenza, 0, true)); id = startups.length - 1;
        emit Registro(id, msg.sender, "crea", 0, base);
    }
    function prezzo(uint256 id) public view returns (uint256) { Startup storage s = startups[id]; return s.base + s.pendenza * s.vendute; }
    function compra(uint256 id) external {
        uint256 p = prezzo(id); require(startups[id].attiva && crediti[msg.sender] >= p, "crediti insufficienti");
        crediti[msg.sender] -= p; quote[id][msg.sender] += 1; startups[id].vendute += 1;
        emit Registro(id, msg.sender, "compra", 1, p);
    }
    function vendi(uint256 id) external {
        require(quote[id][msg.sender] > 0, "nessuna quota"); startups[id].vendute -= 1;
        uint256 p = prezzo(id); quote[id][msg.sender] -= 1; crediti[msg.sender] += p;
        emit Registro(id, msg.sender, "vendi", 1, p);
    }
    function accreditaLavoro(uint256 id, address chi, uint256 n) external {   // solo il founder: lavoro consegnato = quote demo
        require(msg.sender == startups[id].founder, "solo il founder");
        quote[id][chi] += n; startups[id].vendute += n; emit Registro(id, chi, "lavoro", n, 0);
    }
}
