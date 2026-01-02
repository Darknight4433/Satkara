export interface Command {
    type: string;
    payload?: any;
}

export interface User {
    name: string;
    role: string;
}

export interface Schedule {
    [day: string]: string[];
}

export interface Weather {
    temperature: number;
    windspeed: number;
}

export interface NewsArticle {
    title: string;
    description?: string;
    url?: string;
}

export interface SystemReport {
    cpuUsage: number;
    memoryUsage: number;
    batteryStatus: string;
    wifiStatus: string;
}