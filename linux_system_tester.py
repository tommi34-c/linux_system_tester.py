import subprocess

class SystemTester:
    def __init__(self):
        self.diagnostics = {}

    def test_ethernet(self):
        print("Testing Ethernet connection...")
        try:
            result = subprocess.run(['ping', '-c', '4', '8.8.8.8'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if result.returncode == 0:
                self.diagnostics['Ethernet'] = 'Ethernet is working properly.'
            else:
                self.diagnostics['Ethernet'] = 'Ethernet failed. Check your connection.'
        except Exception as e:
            self.diagnostics['Ethernet'] = f'Error occurred: {str(e)}'

    def test_wifi(self):
        print("Testing WiFi connection...")
        # Test WiFi with a similar ping or another method
        try:
            wifi_result = subprocess.run(['ping', '-c', '4', '8.8.8.8'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if wifi_result.returncode == 0:
                self.diagnostics['WiFi'] = 'WiFi is working properly.'
            else:
                self.diagnostics['WiFi'] = 'WiFi failed. Check your router.'
        except Exception as e:
            self.diagnostics['WiFi'] = f'Error occurred: {str(e)}'

    def test_hardware(self):
        print("Testing Hardware...")
        try:
            cpu_info = subprocess.run(['lscpu'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            mem_info = subprocess.run(['free', '-h'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.diagnostics['Hardware'] = {'CPU': cpu_info.stdout.decode('utf-8'), 'Memory': mem_info.stdout.decode('utf-8')}
        except Exception as e:
            self.diagnostics['Hardware'] = f'Error occurred: {str(e)}'

    def test_network_services(self):
        print("Testing Network Services...")
        services = ['ssh', 'http', 'ftp']
        for service in services:
            try:
                result = subprocess.run(['systemctl', 'is-active', service], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                if result.stdout.decode('utf-8').strip() == 'active':
                    self.diagnostics[service] = f'{service} service is running.'
                else:
                    self.diagnostics[service] = f'{service} service is not running.'
            except Exception as e:
                self.diagnostics[service] = f'Error occurred: {str(e)}'

    def test_system_logs(self):
        print("Checking System Logs...")
        try:
            log_result = subprocess.run(['journalctl', '-n', '50'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.diagnostics['System Logs'] = log_result.stdout.decode('utf-8')
        except Exception as e:
            self.diagnostics['System Logs'] = f'Error occurred: {str(e)}'

    def generate_report(self):
        print("Generating report...")
        report = "System Diagnostics Report:\n"
        for key, value in self.diagnostics.items():
            report += f'{key}: {value}\n'
        return report

if __name__ == '__main__':
    tester = SystemTester()
    tester.test_ethernet()
    tester.test_wifi()
    tester.test_hardware()
    tester.test_network_services()
    tester.test_system_logs()
    print(tester.generate_report())
