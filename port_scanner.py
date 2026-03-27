import socket
import argparse
import sys
import concurrent.futures
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn

console = Console()

# Dictionary of common ports to show friendly service names
COMMON_PORTS = {
    20: "FTP-DATA", 21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 69: "TFTP", 80: "HTTP", 110: "POP3", 119: "NNTP",
    123: "NTP", 135: "RPC", 139: "NetBIOS", 143: "IMAP", 443: "HTTPS",
    445: "SMB", 465: "SMTPS", 514: "Syslog", 587: "SMTP (Submission)",
    993: "IMAPS", 995: "POP3S", 3306: "MySQL", 3389: "RDP", 5222: "XMPP",
    5432: "PostgreSQL", 5900: "VNC", 6379: "Redis", 8000: "HTTP Alt",
    8080: "HTTP Alt", 8443: "HTTPS Alt"
}

def scan_port(target_ip, port, timeout):
    """Attempt to connect to a specific port on the target IP."""
    try:
        # Create a socket object (IPv4, TCP)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        
        # connect_ex returns 0 if connection succeeds, else error code
        result = sock.connect_ex((target_ip, port))
        sock.close()
        
        if result == 0:
            return port, True
        return port, False
    except socket.error:
        return port, False

def run_scan(target, start_port, end_port, threads, timeout):
    """Run the port scanner against a given target."""
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        console.print(f"[bold red]Error: Could not resolve hostname '{target}'.[/bold red]")
        sys.exit(1)

    console.print(f"\n[bold blue]Starting scan on target:[/bold blue] {target} ({target_ip})")
    console.print(f"[bold blue]Time started:[/bold blue] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    console.print(f"[bold blue]Ports to scan:[/bold blue] {start_port} to {end_port} (Threads: {threads})\n")

    open_ports = []
    
    # Using Rich's Progress bar to create a neat UI
    with Progress(
        SpinnerColumn(),
        "[progress.description]{task.description}",
        BarColumn(),
        "[progress.percentage]{task.percentage:>3.0f}%",
        TextColumn("({task.completed}/{task.total} ports)"),
        console=console,
    ) as progress:
        
        scan_task = progress.add_task("[cyan]Scanning ports...", total=(end_port - start_port + 1))
        
        # Use ThreadPoolExecutor for fast, concurrent scanning
        with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
            # Create a dictionary mapping the future to its port number
            future_to_port = {
                executor.submit(scan_port, target_ip, port, timeout): port 
                for port in range(start_port, end_port + 1)
            }
            
            # As each thread completes, check the result and update progress bar
            for future in concurrent.futures.as_completed(future_to_port):
                port = future_to_port[future]
                try:
                    scanned_port, is_open = future.result()
                    if is_open:
                        open_ports.append(scanned_port)
                except Exception as e:
                    pass
                finally:
                    progress.advance(scan_task)

    # Print results in a neat table format using Rich
    if open_ports:
        open_ports.sort()
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Port", style="cyan", justify="right")
        table.add_column("Status", style="green")
        table.add_column("Service", style="yellow")
        
        for p in open_ports:
            service = COMMON_PORTS.get(p, "Unknown")
            table.add_row(str(p), "OPEN", service)
            
        console.print("\n[bold green]Scan Completed! Found open ports:[/bold green]")
        console.print(table)
    else:
        console.print("\n[bold yellow]Scan Completed! No open ports found in the specified range.[/bold yellow]")

if __name__ == "__main__":
    # Create an argument parser for the CLI
    parser = argparse.ArgumentParser(description="A neat, fast, multi-threaded Network Port Scanner.")
    parser.add_argument("target", help="The target IP address or hostname to scan (e.g., scanme.nmap.org or 127.0.0.1).")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port (default: 1).")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port (default: 1024).")
    parser.add_argument("-t", "--threads", type=int, default=100, help="Number of concurrent threads (default: 100).")
    parser.add_argument("--timeout", type=float, default=1.0, help="Timeout in seconds for each port check (default: 1.0).")
    
    args = parser.parse_args()
    
    # Validating port range
    if args.start < 1 or args.end > 65535 or args.start > args.end:
        console.print("[bold red]Error: Invalid port range specified. Ports must be between 1 and 65535.[/bold red]")
        sys.exit(1)
        
    try:
        run_scan(args.target, args.start, args.end, args.threads, args.timeout)
    except KeyboardInterrupt:
        console.print("\n[bold red]Scan interrupted by user. Exiting...[/bold red]")
        sys.exit(0)
